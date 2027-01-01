local station = require "bj_dkz4_station"
local entrance = require "bj_dkz4_stairs"

local function access(edge, inside, outside, top, cfg)
  local hall = -7-cfg.drop
  local function link(a,b)
    edge(inside,a,b,2.2)
  end
  for _, sx in ipairs({-1,1}) do
    for _, x in ipairs({0,28}) do
      local p = {sx*x,0,hall}
      for _, step in ipairs({{2,hall},{7.5,(hall+top)/2},{9,(hall+top)/2},{14.5,top},{16,top}}) do
        local q = {sx*(x+step[1]),0,step[2]}
        link(p,q)
        p = q
      end
      for _, sy in ipairs({-1,1}) do
        link(p,{sx*(x+16),sy*4.37,top})
      end
    end
    for _, sy in ipairs({-1,1}) do
      local a, b = {0,sy*4,hall}, {sx*28,sy*4,hall}
      if sx == 1 then link({0,0,hall},a) end
      link(a,b)
      link(b,{sx*28,0,hall})
      link(b,{sx*28,sy*15,hall})
      entrance(edge,inside,outside,sx*28,sy,true,cfg)
    end
  end
end

local function signs(board,s,drop)
  for _, x in ipairs({-28,28}) do
    board(x,s*31.28,3.33,s,4.85,.61)
    board(x,s*8.61,-4.03-drop,s,5.3,.5)
  end
  for _, x in ipairs({-48,-24,0,24,48}) do
    board(x,s*10.29,-11.58-drop,-s,4.84,.71)
  end
end

return function(depth)
  local drop = depth-15
  return station({
    drop = drop, stairLayers = {},
    prefix = "guomao_", trackZ = -depth, trackY = 7.5, waitY = 4.37, signY = 3.04,
    stops = {-48,-44,-36,-24,-16,-12,0,12,16,24,36,44,48,58},
    lo = {-60.5,-32.6,-depth-.6}, hi = {60.5,32.6,4.6},
    halfWidth = 10.6, halfHeight = 4, centreZ = -11.1-drop,
    access = access, signs = function(board,s) signs(board,s,drop) end
  })
end
