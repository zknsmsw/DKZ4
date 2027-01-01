local thirdRail = require "bj_dkz4_track_type"

function data()
  -- The station box replaces the procedural bore only between the platform ends.
  local track = thirdRail()
  track.name = "北京地铁 · 地下站内专用"
  track.desc = "仅用于地下站内。地下正线请铺设“北京地铁第三轨 · 地铁隧道”。"
  track.yearFrom, track.yearTo = -1, -1
  track.tunnelWallMaterial = "track/bj_dkz4/station_bore.mtl"
  track.tunnelHullMaterial = track.tunnelWallMaterial
  return track
end
