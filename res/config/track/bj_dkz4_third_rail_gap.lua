local track = require "bj_dkz4_track_type"

function data()
  -- Static segments can extend into a neighbouring route beyond the frog.
  -- Use plain concrete track for both straight pieces and single sleepers.
  local t = track()
  t.name = "北京地铁第三轨 · 道岔断口"
  t.desc = "80 km/h。用于渡线斜接线、交叉口和道岔短段。省去接触轨和护罩，请保持电气化。"
  t.sleeperModel = "railroad/tracks/single_sleeper_high_speed.mdl"
  t.trackStraightModel = {
    "railroad/tracks/2m_high_speed.mdl",
    "railroad/tracks/4m_high_speed.mdl",
    "railroad/tracks/8m_high_speed.mdl",
    "railroad/tracks/16m_high_speed.mdl",
  }
  return t
end
