# Algorithmic Relativism a 7D-continuum Engine 
An architectural proof-of-concept exploring **Algorithmic Relativism**—the philosophy of routing and shaping digital payloads through non-discrete, multi-dimensional geometric physics continuums. Rather than modifying software data via rigid binary conditional logic gates (`if/else`), this codebase maps raw text data inside an abstract, continuous 7-axis coordinate map and subjects it to simulated physics metrics like temporal dilation and spatial curvature.

The system isolates a single coordinate token across **7 Continuous Architectural Axes**:
*   `t1, t2, t3` (The Temporal Vector): A 3D landscape modeling the volume, flow rate, and alternative drift variables of a timeline.
*   `x, y, z` (Physical Space): A 3D standard spatial layout representing width, height, and depth.
*   `u` (The Universal Modifier): An un-anchored scalar state determining overall existential weight and system amplification.

## Sensor stream adapter

`neuromatic_sensor.py` provides a hardware-neutral input adapter for live samples supplied by a sensor bridge. It accepts one JSON object per line, with exactly seven finite numeric values in `t1, t2, t3, x, y, z, u` order:

```json
{"vector_7d": [0.05, 0.5, 1.0, 1.0, 1.0, 1.0, 5.0]}
```

Read from standard input with `python neuromatic_sensor.py`, or from a serial device with `python neuromatic_sensor.py --port /dev/ttyUSB0 --baud 115200` (use the appropriate device name on your system). Serial mode requires the optional `pyserial` package; stdin mode uses only the Python standard library. The adapter validates and re-emits samples as JSON Lines and does not save or transmit them elsewhere. A sensor or bridge must emit the documented format; the adapter does not interpret raw EEG or establish that a signal represents thoughts or consciousness.

## The Relativistic Equations Behind the Mutation
1. **Pythagorean Magnitudes:** The system takes multi-dimensional positions and extracts their true scalar distance from the origin point via Euclidean calculation.
2. **Temporal Waves (`math.sin`):** The timeline vectors are routed through a smooth harmonic wave function, causing time dilation to fluctuate cyclically.
3. **Hyperbolic Barriers (`math.cosh`):** The space vectors are fed into an exponential hyperbolic scale function. The further an object travels from the origin, the faster space stretches out, dampening the data's final energy score to counteract cosmic collapse.

## Engineering Philosophy Statement
"Software design does not have to be a flat, predictable spreadsheet. Technology should mirror the multi-layered mechanics of our own thoughts and our expanding universe. By combining mathematical relativity with structural data routing, we prove that raw logic can be fluid, organic, and infinite."
