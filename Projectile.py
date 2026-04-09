# -*- coding: utf-8 -*-
"""
Created on Thu Apr  9 09:51:53 2026

@author: nepor
"""

import pandas as pd
import sys
import os

#configure your root project in order to have no problems with execution
project_root = r"D:\Codigos_VSCODE\IME\trajectory_projectiles_simulator"
sys.path.insert(0, project_root)
print("EXISTS:", os.path.exists(project_root))
print("CONTENTS:", os.listdir(project_root))
import pyBallistics
print("IMPORT OK")

import pyBallistics.constants as constants
import pyBallistics.drag as drag
import pyBallistics.points as points


class Projectile:
    def __init__(self,
                 initial_velocity: float,   # initial velocity (ft/s)
                 fire_angle: float,         # firing angle (degrees)
                 drag_function: str,        # drag function (e.g., G1, G7)
                 drag_coefficient: float,   # ballistic coefficient
                 mass: float,               # projectile mass (lb or grains depending on model)
                 x0: float = 0.0,           # initial x position (ft)
                 y0: float = 0.0,           # initial y position (ft)
                 z0: float = 0.0,           # initial z position (ft)
                 wind_speed: float = 0.0,   # wind speed (ft/s)
                 wind_angle: float = 0.0    # wind angle (degrees)
                 ):
        
        # Initial parameters
        self.initial_velocity = initial_velocity
        self.fire_angle = fire_angle
        self.drag_function = drag_function
        self.drag_coefficient = drag_coefficient
        self.mass = mass
        self.x0 = x0
        self.y0 = y0
        self.z0 = z0

        # Environment (imperial units)
        self.gravity = constants.GRAVITY   # gravity from pyballistics (ft/s²)
        self.wind_speed = wind_speed
        self.wind_angle = wind_angle

        # Results (trajectories) - initialized with column labels
        cols = ["t", "x", "y", "z", "vx", "vy", "vz", "v"]
        # t = time
        # x, y and z axes
        # vx, vy and vz velocity components
        # v = sqrt(vx^2 + vy^2 + vz^2)
        self.trajectory = pd.DataFrame(columns=cols)          # ideal trajectory
        self.radar_measures = pd.DataFrame(columns=cols)      # noisy radar trajectory
        self.improved_trajectory = pd.DataFrame(columns=cols) # filtered trajectory (Kalman + CNN, LSTM...)
