import unittest, math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from crimson_eye import CrimsonEyeEngine, COLS, ROWS
class TestOriginalEye(unittest.TestCase):
    def test_grid(self):
        e=CrimsonEyeEngine()
        self.assertEqual((COLS,ROWS),(168,74))
        chars, rgb=e.render_frame(0,0,0,1.08,.72,0)
        self.assertEqual(chars.shape,(74,168))
        self.assertEqual(rgb.shape,(74,168,3))
        self.assertGreater((rgb.max(2)>100).sum(),1200)
    def test_gaze_and_click(self):
        for x,y in [(-.9,0),(.9,0),(0,-.9),(0,.9)]:
            e=CrimsonEyeEngine()
            for i in range(120):
                yaw,pitch,pupil,lid,threat=e.step_physics(1/60,x,y,i/60)
            self.assertAlmostEqual(yaw,x*.56,delta=.035)
            self.assertAlmostEqual(pitch,y*.44,delta=.035)
            opened=e.render_frame(0,yaw,pitch,pupil,lid,0)[1]
            closed=e.render_frame(0,yaw,pitch,pupil,0,0)[1]
            reopened=e.render_frame(0,yaw,pitch,pupil,lid,0)[1]
            self.assertGreater(np.mean(np.abs(opened.astype(float)-closed)),8)
            self.assertTrue(np.array_equal(opened,reopened))
            glitch=e.render_frame(0,yaw,pitch,pupil,lid,0,.85)[1]
            self.assertGreater(np.mean(np.abs(opened.astype(float)-glitch)),4)
    def test_pupil_constricts(self):
        e=CrimsonEyeEngine()
        for i in range(120): far=e.step_physics(1/60,1,1,i/60)[2]
        for i in range(120): near=e.step_physics(1/60,0,0,2+i/60)[2]
        for i in range(30): click=e.step_physics(1/60,0,0,4+i/60,1)[2]
        self.assertGreater(far-near,.35)
        self.assertGreater(near-click,.17)
if __name__=='__main__': unittest.main()
