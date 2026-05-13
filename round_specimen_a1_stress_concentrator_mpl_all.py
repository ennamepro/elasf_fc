#!/usr/bin/env python

### code aster analysis with Matplotlib visualization
### by MJB
### 2025-04-29

"""
Stress concentration visualization for round specimen using Matplotlib.

Generates 3D surface plot of stress concentration factor (αₖ) as function of notch radius and specimen radius. Uses analytical formula for parametric study under axial tension.

Key Parameters:
- Load force: 1000 N (uniform pressure on end face)
- Notch radius (undercut_radius): 1.5-12.5 mm (step 0.5 mm)
- Bar radius (bar_radius): 15-27 mm (step 0.5 mm)

Formula:
s_con_tension = 3.04 - 5.42*(2*u_r/(2*b_r)) + 6.27*(2*u_r/(2*b_r))**2 - 2.89*(2*u_r/(2*b_r))**3

Output:
- 3D surface plot saved as SVG: round_specimen_a1_stress_concentrator.svg

Dependencies:
- NumPy for array operations and meshgrid
- Matplotlib for 3D plotting and visualization

Usage:
python round_specimen_a1_stress_concentrator_mpl_all.py
"""

# import time module
import time

# record start time
start_time = time.time()

# import other modules
import numpy as np
import matplotlib.pyplot as plt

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

# create 3D plot preliminiaries
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(u_r, b_r, s_con, cmap='viridis', alpha=1)

# 3D plot panes: set edge colors and disable fill
ax.xaxis.pane.set_edgecolor('black')
ax.yaxis.pane.set_edgecolor('black')
ax.zaxis.pane.set_edgecolor('black')
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False

# 3D plot axes: customize grid appearance
ax.xaxis._axinfo["grid"].update({"linewidth": 0.25, "color": "green", "linestyle": "-"})
ax.yaxis._axinfo["grid"].update({"linewidth": 0.25, "color": "green", "linestyle": "-"})
ax.zaxis._axinfo["grid"].update({"linewidth": 0.25, "color": "green", "linestyle": "-"})

# 3D plot fonts
plt.rcParams['font.family'] = 'Ubuntu'

# 3D plot labels
ax.set_xlabel('Notch radius  mm', fontsize=8)
ax.set_ylabel('Sample radius  mm', fontsize=8)
ax.set_zlabel('Stress concentrator factor αk', fontsize=8)

# 3D plot ticks parameters
ax.tick_params(axis='both', which='major', labelsize=8, labelcolor='k')

# 3D plot plot type
ax.set_proj_type('ortho')

# 3D plot plot view point
ax.view_init(elev=20, azim=40)

# save figure as SVG
plt.savefig("round_specimen_a1_stress_concentrator.svg", format="svg", transparent=True)
plt.close()

# time calculation
end_time = time.time()
print(f'The time of execution of the program is: {end_time-start_time} s')
