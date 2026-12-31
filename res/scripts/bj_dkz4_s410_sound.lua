local sound = require "soundsetutil"

-- Keep the game's modern electric / coach running sounds. The electric set
-- has no door events to override, so register both events on both car types.
return function(motor)
  local set = sound.makeSoundSet()
  local distance = motor and 25 or 20
  local drive = motor and "vehicle/train_electric_modern/drive.wav" or "vehicle/waggon_modern/_waggon_modern.wav"
  local wheels = motor and "vehicle/train/wheels_ringing1.wav" or "vehicle/train/wheels_ringing2.wav"
  local brake = motor and "vehicle/train_electric_modern/_brakes.wav" or "vehicle/train/brakes.wav"
  sound.addTrackParam01(set, drive, distance, {{0, 0}, {1, 1}}, {{0, 1}, {1, 1.15}}, "speed01")
  sound.addTrackSqueal(set, wheels, distance)
  sound.addTrackBrake(set, brake, distance, 0.5)
  local clacks = {}
  for i = 1, 10 do
    clacks[i] = "vehicle/clack/modern/part_" .. i .. ".wav"
  end
  sound.addEventClacks(set, clacks, 15, 10)
  if motor then
    sound.addEvent(set, "horn", {"vehicle/train_electric_modern/horn_11.wav"}, 50)
  end
  sound.addEvent(set, "openDoors", {"vehicle/bj_dkz4_s410/open.wav"}, 5)
  sound.addEvent(set, "closeDoors", {"vehicle/bj_dkz4_s410/close.wav"}, 5)
  return set
end
