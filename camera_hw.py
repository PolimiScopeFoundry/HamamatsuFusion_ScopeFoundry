# -*- coding: utf-8 -*-
"""
"""
from ScopeFoundry import HardwareComponent
from hamamatsu_library import Camera

class HamamatsuHW(HardwareComponent):

    def setup(self):
        self.settings.New('temperature', dtype=float, unit=chr(176)+'C',
                          spinbox_decimals=1, initial=0.0, ro=True)
        self.settings.New('exposure_time', dtype=float, spinbox_step=0.01,
                          spinbox_decimals=6, initial=0.01, unit='s',
                          reread_from_hardware_after_write=True, vmin=0, vmax=10)
        self.settings.New('line_interval', dtype=float, spinbox_step=0.00001,
                          spinbox_decimals=8, initial=0.00001, unit='s',
                          reread_from_hardware_after_write=True, vmin=0, vmax=10)

        # --- Nuovi parametri read-only ---
        self.settings.New('readout_time', dtype=float, unit='s',
                          spinbox_decimals=8, initial=0.0, ro=True)
        self.settings.New('frame_rate', dtype=float, unit='fps',
                          spinbox_decimals=4, initial=0.0, ro=True)
        self.settings.New('frame_time', dtype=float, unit='s',
                          spinbox_decimals=6, initial=0.0, ro=True)
        self.settings.New('num_pixels', dtype=int, initial=2304*2304, ro=True)

    def connect(self):
        self.camera_device = Camera()
        self.camera_device.camera_open()

        self.settings.temperature.hardware_read_func            = self.make_getter('sensor_temperature')
        self.settings.exposure_time.hardware_read_func          = self.make_getter('exposure_time')
        self.settings.exposure_time.hardware_set_func           = self.make_setter('exposure_time')
        self.settings.line_interval.hardware_read_func          = self.make_getter('internal_line_interval')
        self.settings.line_interval.hardware_set_func           = self.make_setter('internal_line_interval')
        self.settings.readout_time.hardware_read_func           = self.make_getter('timing_readout_time')
        self.settings.frame_rate.hardware_read_func    = self.make_getter('internal_frame_rate')
        self.settings.frame_time.hardware_read_func = self.make_getter('internal_frame_interval')
        # num_pixels non ha getter, è fisso 2304x2304

        self.read_from_hardware()

    def make_getter(self, param_name):
        return lambda: self.camera_device.get_one_parameter(param_name)

    def make_setter(self, param_name):
        return lambda val: self.camera_device.set_one_parameter(param_name, val)

    def disconnect(self):
        if hasattr(self, 'camera_device'):
            self.camera_device.close()
            del self.camera_device

        for lq in self.settings.as_list():
            lq.hardware_read_func = None
            lq.hardware_set_func  = None

"""     def get_temperature(self):
        val = self.camera_device.get_one_parameter("sensor_temperature")
        return val
    
    def get_exposure_time(self):
        val = self.camera_device.get_one_parameter("exposure_time")
        return val
    
    def set_exposure_time(self, val):
        self.camera_device.set_one_parameter("exposure_time", val)

    def get_internal_line_interval(self):
        val = self.camera_device.get_one_parameter("internal_line_interval")
        return val
    
    def set_internal_line_interval(self, val):
        self.camera_device.set_one_parameter("internal_line_interval", val)
 """