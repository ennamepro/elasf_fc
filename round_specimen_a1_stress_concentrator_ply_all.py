#!/usr/bin/env python

### code aster analysis with Plotly visualization
### by MJB
### 2025-04-24

"""
Stress concentration visualization for round specimen using Plotly.

Generates interactive 3D surface plot of stress concentration factor (αk) as function of notch radius
and specimen radius. Uses analytical formula for parametric study under axial tension.
Saves interactive HTML plot for web viewing.

Key Parameters:
- Load force: 1000 N (uniform pressure on end face)
- Notch radius (undercut_radius): 1.5-12.5 mm (step 0.5 mm)
- Bar radius (bar_radius): 15-27 mm (step 0.5 mm)

Formula:
s_con_tension = 3.04 - 5.42*(2*u_r/(2*b_r)) + 6.27*(2*u_r/(2*b_r))**2 - 2.89*(2*u_r/(2*b_r))**3

Output:
- Interactive 3D plot displayed in browser
- HTML file: round_specimen_a1_stress_concentrator.html

Dependencies:
- NumPy for array operations and meshgrid
- Plotly Graph Objects for interactive 3D surface plotting

Usage:
python round_specimen_a1_stress_concentrator_ply_all.py
"""

# import time module
import time

# record start time
start_time = time.time()

# import other modules
import plotly.graph_objects as go
import numpy as np

# model parameters

# number of decimals
nod = 2

# load force in N
load_force = 1000

# load moment in N*mm (unused in tension case)
load_moment = 1000

# load torsion in N (unused in tension case)
load_torsion = 1000

# hole radius in mm, u_r
undercut_radius_min = 1.5
undercut_radius_max = 12.5
undercut_radius_step = 0.5

# plate_width in mm, b_r
bar_radius_min = 15
bar_radius_max = 27
bar_radius_step = 0.5

# figure parameters: create meshgrid for parametric surface plot
u_r = np.arange(undercut_radius_min, undercut_radius_max, undercut_radius_step)
b_r = np.arange(bar_radius_min, bar_radius_max, bar_radius_step)
u_r, b_r = np.meshgrid(u_r, b_r)

# stress concentrators: analytical formula for tension
s_con_tension = 3.04 - 5.42*(2*u_r/(2*b_r)) + 6.27*(2*u_r/(2*b_r))**2 - 2.89*(2*u_r/(2*b_r))**3
sigma_nominal_tension = (load_force) / (np.pi*(b_r-u_r)**2)
sigma_max_tension = s_con_tension * sigma_nominal_tension
s_con = (sigma_max_tension) / (sigma_nominal_tension)

# figure settings: create 3D surface plot
fig = go.Figure(data=[go.Surface(x=u_r, y=b_r, z=s_con)])

# figure axes: customize labels for scene
fig.update_layout(scene = dict(
    xaxis=dict(
        title=dict(
            text='X axis: Notch radius  mm'
        )
                ),
    yaxis=dict(
        title=dict(
            text='Y axis: Specimen radius  mm'
        )
                ),
    zaxis=dict(
        title=dict(
            text='Z axis: Stress concentrator factor αₖ  -'
        )
                ),),)

# figure layout: apply dark theme and title
template = "plotly_dark"
fig.update_layout(template=template, title=dict(text="Round specimen a1"))

# figure show: display interactive plot and save HTML
fig.show()
fig.write_html('round_specimen_a1_stress_concentrator.html', auto_open=False)

# time calculation
end_time = time.time()
print(f'The time of execution of the program is: {end_time-start_time} s')
