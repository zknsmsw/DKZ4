local identity = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1}
local dir = "railroad/bj_dkz4/portal/"
local materials = {
  structure = "station/rail/bj_dkz4/structure.mtl",
  lights = "station/rail/bj_dkz4/lights.mtl",
  concrete = "track/bj_dkz4/concrete.mtl"
}

return function(kind, lo, hi)
  local lods = {}
  local distances = {0, 180, 600, 4000}
  for i = 1,3 do
    local children = {}
    for _, part in ipairs({"structure", "concrete", "lights"}) do
      if part ~= "lights" or (i < 3 and kind ~= "middle") then
        table.insert(children, {
          name = part, transf = identity, materials = {materials[part]},
          mesh = dir .. kind .. "_" .. part .. "_lod" .. (i-1) .. ".msh"
        })
      end
    end
    lods[i] = {
      node = {name = "RootNode", transf = identity, children = children},
      static = false, visibleFrom = distances[i], visibleTo = distances[i+1]
    }
  end
  return {
    version = 1, metadata = {}, lods = lods,
    boundingInfo = {bbMin = {-1.55,lo,kind == "middle" and 7.89 or -.16}, bbMax = {8,hi,10.55}},
    collider = {type = "MESH", params = {}, transf = identity}
  }
end
