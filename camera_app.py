# -*- coding: utf-8 -*-
"""

"""
from ScopeFoundry import BaseMicroscopeApp

class camera_app(BaseMicroscopeApp):
    

    name = 'camera_app'
    
    def setup(self):
        
        #Add hardware components
        print("Adding Hardware Components")
        from camera_hw import HamamatsuHW
        self.add_hardware(HamamatsuHW(self))
        
        # Add measurement components
        print("Create Measurement objects")
        from camera_measure import HamamatsuMeasure
        self.add_measurement(HamamatsuMeasure(self))


if __name__ == '__main__':
    import sys

    
    app = camera_app(sys.argv)

    sys.exit(app.exec_())