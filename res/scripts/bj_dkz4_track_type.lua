return function()
  local dir = "railroad/bj_dkz4/"
  local hidden = dir .. "hidden_pole.mdl"
  local railBase, railHeight = 0.38, 0.15
  return {
    name = "北京地铁第三轨 · 80 km/h",
    desc = "请开启电气化。地下区间需要带灯拱壁时选“北京地铁第三轨 · 地铁隧道”。反向铺轨可改变接触轨位置，渡线和交叉处请选“道岔断口”。",
    yearFrom = 1969, yearTo = 0,
    shapeWidth = 4, shapeStep = 4, shapeSleeperStep = 2 / 3,
    ballastHeight = 0.30, ballastCutOff = 0.10,
    sleeperBase = 0.30, sleeperLength = 0.24, sleeperWidth = 2.60,
    sleeperHeight = 0.08, sleeperCutOff = 0.04,
    railTrackWidth = 1.435, railBase = railBase, railHeight = railHeight,
    railWidth = 0.07, railCutOff = 0.02,
    trackDistance = 5, embankmentSlopeLow = 0.75, embankmentSlopeHigh = 2.5,
    speedLimit = 80 / 3.6, speedCoeffs = {0.85, 30, 0.6},
    minCurveRadius = 44, minCurveRadiusBuild = 60,
    maxSlopeBuild = 0.075, maxSlope = 0.12, maxSlopeShape = 0.15,
    slopeBuildSteps = 2, cost = 80,

    -- TF2 still needs valid wire geometry for electrification and junctions.
    catenaryBase = 5.917 + railBase + railHeight, catenaryHeight = 1.35,
    catenaryPoleDistance = 25, catenaryMaxPoleDistanceFactor = 2,
    catenaryMinPoleDistanceFactor = 0.8,
    catenaryPoleModel = hidden, catenaryMultiPoleModel = hidden,
    catenaryMultiGirderModel = hidden, catenaryMultiInnerPoleModel = hidden,
    catenaryMaterial = "track/bj_dkz4/hidden.mtl",

    ballastMaterial = "track/ballast.mtl", sleeperMaterial = "track/sleeper_concrete.mtl",
    railMaterial = "track/rail.mtl", tunnelWallMaterial = "track/bj_dkz4/concrete.mtl",
    tunnelHullMaterial = "track/tunnel_hull.mtl",
    fillGroundTex = "ballast_fill_stone.lua", borderGroundTex = "ballast.lua",
    bumperModel = "railroad/bumper.mdl", switchSignalModel = "railroad/switch_box.mdl",
    -- A curve uses two rail instances but only one sleeper per step.
    railModel = "railroad/tracks/single_rail.mdl",
    sleeperModel = dir .. "sleeper.mdl",
    trackStraightModel = {dir .. "2m.mdl", dir .. "4m.mdl", dir .. "8m.mdl", dir .. "16m.mdl"}
  }
end
