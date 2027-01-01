-- Keep the station box and the two lined approaches on separate tunnel types.
return function(island, depthIndex)
  local kind = island and "guomao" or "bajiao"
  local original = island and 15 or 10
  local depth = depthIndex == 0 and original or (depthIndex == 2 and 25 or 20)
  local z = -depth
  if depth ~= original then kind = kind .. "_" .. depth end
  local function tunnel(name, tunnelType)
    return {
      type = "TRACK", params = {type = name, catenary = true},
      edgeType = "TUNNEL", edgeTypeName = tunnelType,
      alignTerrain = false, edges = {}, snapNodes = {}
    }
  end
  -- Break the standard tunnel at both platform ends. A track material change
  -- alone left the approach's stone lining running through the whole station.
  local interior = tunnel("bj_dkz4_station_track.lua", "bj_dkz4_station_bore.lua")
  local approaches = tunnel("bj_dkz4_tunnel.lua", "bj_dkz4_metro.lua")
  approaches.snapNodes = {0,3,4,7}
  local result = {
    cost = island and 520000 or 390000, maintenanceCost = island and 52000 or 39000,
    models = {{
      id = "station/rail/bj_dkz4/" .. kind .. ".mdl",
      transf = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1}
    }},
    edgeLists = {interior, approaches}, terminalGroups = {},
    terrainAlignmentLists = {{type = "EQUAL", faces = {}, slopeLow = .75, slopeHigh = 2.5}},
    groundFaces = {}, colliders = {}
  }
  local function entrance(x, s)
    local lip = island and 28.5 or 31.1
    local function rect(w, from, to)
      local a, b = math.min(s*from,s*to), math.max(s*from,s*to)
      return {{x-w,a,0},{x+w,a,0},{x+w,b,0},{x-w,b,0}}
    end
    table.insert(result.terrainAlignmentLists[1].faces,rect(3.5,lip-8.8,lip+4))
    table.insert(result.groundFaces, {
      face = rect(3.5,lip-8.8,lip+4), modes = {{type = "FILL", key = "town_concrete.lua"}}
    })
    table.insert(result.groundFaces, {
      face = rect(1.94,lip-7.6,lip), modes = {{type = "FILL", key = "hole.lua"}}
    })
    table.insert(result.colliders, {
      type = "BOX", params = {halfExtents = {2.6,5.4,3.8}},
      transf = {1,0,0,0, 0,1,0,0, 0,0,1,0, x,s*(lip-2.8),.25,1}
    })
  end
  for i, side in ipairs({-1,1}) do
    local direction = island and side or -side
    local y = side*(island and 7.5 or 2.5)
    local function segment(list, a, b)
      for _, x in ipairs({a,b}) do
        table.insert(list.edges,{{direction*x,y,z},{direction*(b-a),0,0}})
      end
    end
    segment(interior,-60,0)
    segment(interior,0,60)
    segment(approaches,-72,-60)
    segment(approaches,60,72)
    result.terminalGroups[i] = {terminals = {{0,i-1}}, vehicleNodeOverride = 4*(i-1)+1}
    if island then
      entrance(-28,side)
      entrance(28,side)
    else
      entrance(0,side)
    end
  end
  return result
end
