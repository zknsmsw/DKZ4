local station = require "bj_dkz4_station"
local entrance = require "bj_dkz4_stairs"

local function access(edge, inside, outside, top, cfg)
  -- The two original paid areas have no internal passage between platforms.
  for _, side in ipairs({-1,1}) do
    edge(inside,{0,side*5.63,top},{0,side*13,top},1.1)
    entrance(edge,inside,outside,0,side,false,cfg)
  end
end

local function signs(board,s,drop)
  board(0,s*33.88,3.33,s,4.85,.61)
  for _, x in ipairs({-52,-28,-12,12,28,52}) do
    board(x,s*10.89,-6.58-drop,-s,5.3,.64)
  end
end

return function(depth)
  local drop = depth-10
  return station({
    drop = drop, stairLayers = {},
    prefix = "bajiao_", trackZ = -depth, trackY = 2.5, waitY = 5.63, signY = 6.96, junction = 24.5,
    lo = {-60.5,-35.2,-depth-.6}, hi = {60.5,35.2,4.6},
    halfWidth = 11.3, halfHeight = 3.12, centreZ = -7.06-drop,
    access = access, signs = function(board,s) signs(board,s,drop) end
  })
end
