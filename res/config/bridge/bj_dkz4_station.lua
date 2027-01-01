-- Structural girders, parapets and piers are part of the station mesh.
-- Keep one hidden model per cell so even a bridge with no piers is valid.
function data()
  return {
    name = "北京地铁 · 站内桥面",
    yearFrom = -1, yearTo = -1, carriers = {"RAIL"}, speedLimit = 80/3.6,
    pillarLen = 3, pillarMinDist = 10000, pillarMaxDist = 10000, pillarTargetDist = 10000,
    cost = 200, costFactors = {10, 2.5, 1},
    pillarGroundTexture = "shared/dirt.gtex.lua", pillarGroundTextureOffset = 2,
    updateFn = function(params)
      local function cells(intervals)
        local result = {}
        for i = 1, #intervals do
          result[i] = {{{
            id = "railroad/bj_dkz4/hidden_pole.mdl",
            transf = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1}
          }}}
        end
        return result
      end
      return {pillarModels = cells(params.pillarHeights), railingModels = cells(params.railingIntervals)}
    end
  }
end
