# Automotive motion and mechanical-density rules

Automotive images should carry the story. Historical context, people, documents, showrooms, and lifestyle scenes may establish meaning, but should rarely dominate a clip.

## Default density target

- In most 5–10-second clips, devote roughly 65–80% of visible time to a moving car, moving component, or clear mechanical state change.
- Compress passive context to one short setup, reaction, or overlay, usually no more than 1–2 seconds.
- Do not place two passive exposition clips back to back. Follow any necessary quiet beat with a mechanically active shot.
- At least 70% of the full storyboard should contain explicit vehicle or component motion. Reflective opening or closing shots may move more slowly but still need wheel rotation, body vibration, airflow, light operation, or another physical change.

These are defaults, not mathematical quotas. A historically important quiet moment may remain when its stillness is the point.

## Mechanical vocabulary

Choose mechanisms appropriate to the exact vehicle and era:

- Engine: starter engagement, crankshaft and piston motion, valvetrain, carburetor or throttle plates, supercharger rotors, turbo impeller, intake pulse, cooling fan, belt drive, exhaust pulse, heat shimmer, backfire.
- Drivetrain: clutch take-up, torque-converter load, gear engagement, propshaft, differential, axle, CV joint, driven-wheel torque, launch squat.
- Chassis: steering effort, tie-rod movement, body roll, brake dive, suspension compression and rebound, tire sidewall deformation, caliper clamping, rotor motion.
- Controls: pedal travel, shifter gate, tachometer sweep, warning lamp, fuel gauge, ignition key, switchgear, door latch, hidden-headlamp motor.
- Electric: inverter pulse, motor rotor, current flow, battery cooling, regenerative deceleration, instant torque, charge indicator, acoustic output hardware.
- Aerodynamics and environment: air through ducts, road spray, dust wake, tire smoke, reflections traveling over bodywork, exhaust condensation, heat and airflow visualization.

Do not assign technology that the real vehicle did not have. A 1960s car should not display modern digital interfaces or active aero unless the shot is explicitly comparative.

## Converting passive story beats

- **Auto show or reveal:** keep audience reaction under one second; reveal the engine layout, driven wheels, rotating platform, dyno rollers, or startup sequence.
- **Documents and regulation:** turn paper into a short overlay while throttle travel, tachometer, exhaust flow, fuel delivery, or vehicle speed visibly changes.
- **Fuel crisis:** emphasize pump nozzle, fuel flow, tank level, hot idle, cooling fan, gauge movement, and the car advancing in line.
- **Luxury or family use:** compress doors and people; show latch action, seat vibration, gear engagement, suspension squat, smooth acceleration, and cabin stability.
- **Design explanation:** move from line drawing to stamping, welding, rotating body shell, lighting hardware, wheel motion, and launch.
- **Long absence:** use disassembly, a flywheel losing speed, engine pulse fading, parts suspended on a lift, dust settling on mechanical forms, then a matched restart.
- **Comparison:** synchronize equivalent components—piston versus rotor, propshaft versus CV shaft, hydraulic brake versus regeneration, exhaust pulse versus current flow.

## Shot construction

Each H3 `detailed_description` should establish:

1. An immediate mechanical hook in the first second.
2. A readable cause-and-effect chain rather than disconnected motion.
3. Camera movement that reveals the mechanism: wheel-level tracking, macro push, cutaway match, underbody chase, rack focus, whip pan, or rotation match.
4. A final mechanical or motion state that creates the next transition.

For the camera path, define all of the following rather than naming one generic move:

- A lens, height, distance, and screen relationship at the opening;
- the physical route taken around, beside, inside, above, or beneath the vehicle;
- the moment where the camera closes distance, crosses the source, becomes occluded, or falls behind;
- the C viewpoint that best explains the mechanism;
- the D viewpoint and momentum that hand off to the next clip.

Vary the dominant grammar across neighboring shots. A static tripod may be used for contrast, but it should normally be broken by subject motion, rack focus, mechanical travel, or a later camera release rather than occupying the entire clip.

Use aggressive motion only where appropriate. Burnouts, drifts, and hard launches belong on closed roads, proving grounds, dynos, or race circuits. Everyday, luxury, family, and historical scenes can feel kinetic through precise mechanisms without reckless driving.

## Still-image companion

The per-shot image prompt must freeze the decisive mechanical keyframe: tire sidewall loaded, suspension compressed, throttle linkage moving, rotor exposed, gauge in motion, fuel visible in a cutaway, or reflections stretched across a moving body. Use smoke, dust, spray, heat shimmer, motion streaks, body attitude, and open space to imply movement without telling the image model to animate.

## Sound

Build rhythm from diegetic mechanics instead of music: starter, firing pulses, intake, supercharger, transmission, axle, tire, suspension, brake, fuel pump, relay, contactor, inverter, cooling system, doors, tools, or dyno rollers. In the default post-dubbing workflow, make these layers prominent and clean, generate no human voice inside H3, preserve narration only as Markdown editorial text, and keep `non_diegetic_music: N/A` unless explicitly overridden.

Sound is camera-relative and must evolve:

- approaching or closing camera distance raises level and restores high-frequency mechanical detail;
- pulling away lowers level, narrows detail, and increases environmental proportion;
- passing a source shifts stereo position and uses restrained Doppler;
- entering a cabin, looking through glass, moving behind a wall, or passing under a canopy filters and reshapes the spectrum;
- visible impacts, gear changes, valve events, tire slip, relay closure, suspension travel, spray, dust, or airflow form rhythmic accents tied to A→B→C→D;
- no important source remains at one unchanging loudness for the complete shot.
