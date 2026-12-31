-- Match the installed concrete-sleeper meshes. The stock submesh order
-- changes at 8 m in the near LOD, and the far LOD is a single textured strip.
local function base(length, sleeper, lod)
  local size = length .. "m_high_speed"
  local dir = sleeper and "single_sleeper_high_speed" or size
  local stem = sleeper and "track_single_sleeper" or size
  local concrete, steel = "track/sleeper_concrete.mtl", "track/rail.mtl"
  local materials = {steel, concrete}
  if sleeper then
    materials = {concrete}
  elseif lod == 2 then
    materials = {"track/track_high_speed.mtl"}
  elseif lod == 0 and length <= 4 then
    materials = {concrete, steel}
  end
  local transf = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1}
  if length == 4 and lod == 0 then
    -- The 4 m source mesh has a 0.1 degree pitch baked into its vertices.
    local c, s = math.cos(math.rad(0.1)), math.sin(math.rad(0.1))
    transf = {c,0,-s,0, 0,1,0,0, s,0,c,0, 0,0,0,1}
  end
  return {
    name = "concrete_track", transf = transf, materials = materials,
    mesh = "railroad/tracks/" .. dir .. "/" .. stem .. "_lod" .. lod .. ".msh"
  }
end

return function(length, sleeper)
  local identity = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1}
  local stem = sleeper and "sleeper" or (length .. "m")
  local distances = {0, 30, 250, 1000}
  local lods = {}
  for i = 1, 3 do
    local conductor = {
      name = "third_rail", transf = identity,
      materials = {"track/bj_dkz4/conductor.mtl"},
      mesh = "railroad/bj_dkz4/" .. stem .. "_lod" .. (i-1) .. ".msh"
    }
    lods[i] = {
      node = {
        name = "RootNode", transf = identity,
        children = {base(length, sleeper, i-1), conductor}
      },
      static = false, visibleFrom = distances[i], visibleTo = distances[i+1]
    }
  end
  local half = length / 2
  return {
    boundingInfo = {bbMin = {-half,-1.30,0.30}, bbMax = {half,1.61,0.84}},
    collider = {
      type = "BOX", params = {halfExtents = {half,1.455,0.27}},
      transf = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0.155,0.57,1}
    },
    lods = lods, metadata = {}, version = 1
  }
end
