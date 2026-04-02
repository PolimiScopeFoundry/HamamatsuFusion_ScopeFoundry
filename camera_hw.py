# -*- coding: utf-8 -*-
"""
"""
from ScopeFoundry import HardwareComponent
from hamamatsu_library import Camera

class HamamatsuHW(HardwareComponent):
    
    
    def setup(self):
        # create Settings (aka logged quantities)   
        self.settings.New('temperature', dtype = float, unit = chr(176)+'C', spinbox_decimals = 1, initial = 0.0, ro=1) 
        self.settings.New('exposure_time', dtype = float, spinbox_step = 0.01, spinbox_decimals = 6, initial = 0.01, unit = 's', 
                          reread_from_hardware_after_write = True, vmin = 0, vmax = 10)
    
    def connect(self):
        # create an instance of the Device
        self.camera_device = Camera()
        self.camera_device.camera_open()
        self.settings.temperature.hardware_read_func = self.get_temperature
        self.settings.exposure_time.hardware_read_func = self.get_exposure_time
        self.settings.exposure_time.hardware_set_func = self.set_exposure_time
        self.read_from_hardware()

    def get_temperature(self):
        val = self.camera_device.get_one_parameter("sensor_temperature")
        return val
    
    def get_exposure_time(self):
        val = self.camera_device.get_one_parameter("exposure_time")
        return val
    
    def set_exposure_time(self, val):
        self.camera_device.set_one_parameter("exposure_time", val)


        
    def disconnect(self):
        if hasattr(self, 'camera_device'):
            self.camera_device.close() 
            del self.camera_device
            
        for lq in self.settings.as_list():
            lq.hardware_read_func = None
            lq.hardware_set_func = None

