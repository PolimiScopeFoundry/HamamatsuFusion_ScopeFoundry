import numpy as np
import PyDAQmx
from PyDAQmx import Task
from PyDAQmx.DAQmxFunctions import DAQmxCfgSampClkTiming, DAQmxCfgDigEdgeStartTrig
#from hamamatsu_library import Camera

internal_clock = 100 * 1e6
total_lines = 2304

line_interval = 20.1029  * 1e-6
exposure = 1000 * 1e-6
readout_time = 0.0469134
dead_time = readout_time - (total_lines - 1) * line_interval

start_line = 0
last_line = 600

laser_voltage = 3.0

ao_sample_rate_initial = 85697
divider = int(round(internal_clock/ao_sample_rate_initial/5))
ao_sample_rate = internal_clock/(divider*5)

frame_time = (total_lines - 1) * line_interval + exposure + dead_time

ao_num_samples = int(round(frame_time * ao_sample_rate))

ao_wave = np.zeros(ao_num_samples, dtype=np.float64)

laser_on_sample = int(start_line * line_interval * ao_sample_rate)
laser_off_sample = int((last_line * line_interval + exposure) * ao_sample_rate)

ao_wave[laser_on_sample:laser_off_sample] = laser_voltage

frame_rate_approx = ao_sample_rate / ao_num_samples

print("approx_frame_rate =", frame_rate_approx)
print("real_frame_rate =", 1 / frame_time)
print("delta_frame_rate =", frame_rate_approx - 1 / frame_time)
print("ao_num_samples =", ao_num_samples)
print("divider =", divider)

print("dead time =", dead_time)

ao_task = Task()
ao_task.CreateAOVoltageChan("/Dev1/ao0","",0.0,5.0,PyDAQmx.DAQmx_Val_Volts,None)
DAQmxCfgSampClkTiming(ao_task.taskHandle,None,ao_sample_rate,PyDAQmx.DAQmx_Val_Rising,PyDAQmx.DAQmx_Val_ContSamps,ao_num_samples)
ao_task.WriteAnalogF64(ao_num_samples,False,10.0,PyDAQmx.DAQmx_Val_GroupByChannel,ao_wave,None,None)

actual_rate = PyDAQmx.float64(0)
ao_task.GetSampClkRate(PyDAQmx.byref(actual_rate))
print(f"ao_sample_rate richiesto = {ao_sample_rate:.6f} Hz")
print(f"ao_sample_rate effettivo = {actual_rate.value:.6f} Hz")
print(f"errore                   = {abs(actual_rate.value - ao_sample_rate):.6f} Hz")
print(f"shift per frame          = {abs(actual_rate.value - ao_sample_rate) / actual_rate.value * ao_num_samples:.4f} campioni")

ctr_task = Task()
ctr_task.CreateCOPulseChanFreq("/Dev1/ctr0","",PyDAQmx.DAQmx_Val_Hz,PyDAQmx.DAQmx_Val_Low,0.0,frame_rate_approx,0.01)
ctr_task.CfgImplicitTiming(PyDAQmx.DAQmx_Val_ContSamps,1000)
DAQmxCfgDigEdgeStartTrig(ao_task.taskHandle,"/Dev1/Ctr0InternalOutput",PyDAQmx.DAQmx_Val_Rising)

ao_task.StartTask()
ctr_task.StartTask()

input()


if __name__ == "__main__":
    import matplotlib.pyplot as plt
    cam = Camera()
    cam.camera_open()
    cam.camera["sensor_mode"] = 12
    cam.prepare_acquisition(300)
    a = cam.acquire_sequence()

    plt.imshow(a[10])
    plt.show()

    for i in range(a.shape[0]):
        print(numpy.mean(a[i]))
    print(time.perf_counter(), a.shape)

    cam.prepare_acquisition(300)
    a = cam.acquire_sequence()
    for i in range(a.shape[0]):
        print(numpy.mean(a[i]))
    print(time.perf_counter(), a.shape)

    cam.close()
