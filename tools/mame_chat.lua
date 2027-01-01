-- mame_chat.lua: type a list of messages into Cortland and write down what it says.
--
--   CHAT_IN=messages.txt CHAT_OUT=out.txt [CHAT_GREEDY=1] tools/run_mame.sh -autoboot_script tools/mame_chat.lua ...
--
-- One message per line in CHAT_IN.  CHAT_OUT gets, for each message, the time the
-- reply took (emulated seconds) and the reply as it appeared on the screen.
-- With CHAT_GREEDY=1 Cortland always picks the most likely word, so the replies can be
-- compared with tools/infer.py.
local msgs = {}
for line in io.lines(os.getenv("CHAT_IN")) do if #line > 0 then msgs[#msgs + 1] = line end end
local out = io.open(os.getenv("CHAT_OUT"), "w")
local greedy = os.getenv("CHAT_GREEDY") == "1"
local snap = os.getenv("CHAT_SNAP") == "1"
local choice, picked = os.getenv("CHAT_MODEL") or "1", nil     -- which card to pick on the first screen
local space = manager.machine.devices[":maincpu"].spaces["program"]
local rowbase = {}
for r = 0, 23 do rowbase[r] = 0x400 + (r % 8) * 0x80 + math.floor(r / 8) * 0x28 end

local function screen()
  local lines = {}
  for r = 0, 23 do
    local s = {}
    for c = 0, 79 do
      local bank = (c % 2 == 0) and 0xE10000 or 0xE00000
      local ch = space:read_u8(bank + rowbase[r] + math.floor(c / 2))
      if ch == 0x20 then ch = 0xDF end          -- the cursor shows as _
      s[#s + 1] = string.char(ch & 0x7F)
    end
    lines[r + 1] = (table.concat(s):gsub("%s+$", ""))
  end
  while #lines > 0 and lines[#lines] == "" do lines[#lines] = nil end
  return lines
end

local WAITING, LINELEN = 0x0FF1, 0x0E12
local i, sent_at, state, seen = 0, 0, "boot", {}
emu.register_frame_done(function()
  local now = emu.time()
  local waiting = space:read_u8(WAITING) == 1 and space:read_u8(0x1000) == 0x18   -- the program is loaded
  local typed = space:read_u8(LINELEN)
  if state == "boot" then
    -- note when each line of the startup text is complete
    local lines = screen()
    for k = 1, #lines do
      if not seen[k] and (lines[k]:sub(-3) == " ok" or lines[k]:sub(1, 8) == "CORTLAND") then
        seen[k] = true; out:write(string.format("# %5.1f s  %s\n", now, lines[k]))
      end
    end
  end
  if not picked and space:read_u8(WAITING) == 2 and space:read_u8(0x1000) == 0x18 then
    picked = now
    out:write(string.format("# %5.1f s  asked which model; picking %s\n", now, choice))
    manager.machine.natkeyboard:post(choice)
  end
  if state == "typing" then          -- the message is being typed; Return starts the reply
    if not waiting then state = "reply"; sent_at = now end
    return
  end
  if not (waiting and typed == 0) then return end
  if state == "boot" then
    out:write(string.format("# ready %.1f s after picking, %.1f s after power on\n", now - (picked or 0), now))
    if greedy then space:write_u8(0x0FF0, 1) end
  end
  if state == "reply" then
    -- the reply is everything after the last "> message" line
    local lines = screen()
    local from = #lines - 1
    while from > 1 and lines[from]:sub(1, 2) ~= "> " do from = from - 1 end
    local reply = {}
    for k = from + 1, #lines - 1 do reply[#reply + 1] = lines[k] end
    out:write(string.format("%.2f\t%s\t%s\n", now - sent_at, msgs[i], table.concat(reply, " ")))
    out:flush()
    if snap then manager.machine.video:snapshot() end
  end
  i = i + 1
  if i > #msgs then out:close(); manager.machine:exit(); return end
  manager.machine.natkeyboard:post(msgs[i] .. "\r")
  state = "typing"
end)
