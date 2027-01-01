local thirdRail = require "bj_dkz4_track_type"

function data()
  local t = thirdRail()
  -- Share the ordinary third rail's availability and continuous outer bore.
  t.name = "北京地铁第三轨 · 地铁隧道"
  t.desc = "地下正线专用，80 km/h，请开启电气化。自带拱顶、照明、管线和检修台。洞门另选“北京地铁隧道”。地面及道岔区请用普通第三轨。"
  local dir = "railroad/bj_dkz4/tunnel/"
  t.sleeperModel = dir .. "sleeper.mdl"
  t.trackStraightModel = {dir .. "2m.mdl", dir .. "4m.mdl", dir .. "8m.mdl", dir .. "16m.mdl"}
  return t
end
