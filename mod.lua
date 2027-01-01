function data()
return {
  info = {
    minorVersion = 13,
    severityAdd = "NONE",
    severityRemove = "CRITICAL",
    name = "北京地铁 1 号线 DKZ4G · S410",
    description = "DKZ4G 六节编组，最高速度 80 km/h。附北京地铁第三轨、高架侧式、地面岛式、国贸式地下岛式和八角游乐园式地下侧式车站。地下正线选“北京地铁第三轨 · 地铁隧道”，开启电气化。洞门在“隧道”菜单中选“北京地铁隧道”。",
    tags = { "Vehicle", "Train", "Multiple Unit", "Track", "Tunnel", "Station", "Asia" },
    authors = { { name = "S410 Project", role = "CREATOR" } }
  },
  postRunFn = function()
    -- Only the original powered variant belongs in the station menu.
    local hidden = {
      ["trainstation_bj_dkz4_third_rail.lua"] = true,
      ["trainstation_bj_dkz4_third_rail_gap.lua"] = true,
      ["trainstation_bj_dkz4_third_rail_gap.luacatenary"] = true,
      ["trainstation_bj_dkz4_station_track.lua"] = true,
      ["trainstation_bj_dkz4_station_track.luacatenary"] = true,
      ["trainstation_bj_dkz4_tunnel.lua"] = true,
      ["trainstation_bj_dkz4_tunnel.luacatenary"] = true,
    }
    local modules = api.res.moduleRep
    for i, name in ipairs(modules.getAll()) do
      if hidden[name] then
        modules.setVisible(i - 1, false)
      end
    end
  end
}
end
