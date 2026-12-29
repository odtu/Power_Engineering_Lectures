# Redrawn figures

The figures of the slides, drawn in one style with Python (`pip install matplotlib schemdraw pillow`).

- `kit.py`: colours, circuit symbols, waveform axes, phasors, solid bodies.
- `EE…_n.py`: the figures, one function each; `@fig('EE463/one_diode_RL')` names the picture it makes.
- `python build.py [filter]` draws them to `EE…/img/*.svg`; `python apply.py [filter]` puts them into the slides.
