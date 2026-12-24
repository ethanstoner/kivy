"""
Color Wheel and Color Picker Tests
==================================
"""

from kivy.tests.common import GraphicUnitTest, UTMotionEvent
from kivy.uix.colorpicker import ColorWheel, ColorPicker


class ColorWheelTest(GraphicUnitTest):
    def test_render(self):
        color_wheel = ColorWheel()
        self.render(color_wheel)

    def test_clicks(self):
        color_wheel = ColorWheel()

        # ColorPicker has a stated default colour (opaque white).
        # ColorWheel has a different default Color (transparent black).
        self.assertEqual(color_wheel.color, [0, 0, 0, 0])

        # Click on corner of widget
        pos = (color_wheel.pos[0], color_wheel.pos[1])
        touch = UTMotionEvent(
            "unittest",
            1,
            {
                "x": pos[0],
                "y": pos[1],
            },
        )
        touch.grab_current = color_wheel
        touch.pos = pos

        color_wheel.on_touch_down(touch)
        color_wheel.on_touch_up(touch)

        # Too far from the center. No effect.
        self.assertEqual(color_wheel.color, [0, 0, 0, 0])

        pos = (
            color_wheel.pos[0] + color_wheel.size[0] / 2,
            color_wheel.pos[1] + color_wheel.size[1] / 4,
        )
        # Click in middle, half-the-radius up.
        touch = UTMotionEvent(
            "unittest",
            1,
            {"x": pos[0], "y": pos[1]},
        )
        touch.grab_current = color_wheel
        touch.pos = pos

        color_wheel.on_touch_down(touch)
        color_wheel.on_touch_up(touch)

        self.assertEqual(color_wheel.color, [0.75, 0.5, 1, 1])


class ColorPickerTest(GraphicUnitTest):
    def test_render(self):
        color_picker = ColorPicker()
        self.render(color_picker)

    def test_set_colour(self):
        color_picker = ColorPicker()
        # ColorPicker has a stated default colour (opaque white).
        # ColorWheel has a different default Color (transparent black).
        self.assertEqual(color_picker.color, [1, 1, 1, 1])

        # Set without alpha
        color_picker.set_color((0.5, 0.6, 0.7))
        self.assertEqual(color_picker.color, [0.5, 0.6, 0.7, 1])

        # Set with alpha
        color_picker.set_color((0.5, 0.6, 0.7, 0.8))
        self.assertEqual(color_picker.color, [0.5, 0.6, 0.7, 0.8])

    def test_set_hsv(self):
        color_picker = ColorPicker(color=(1, 1, 1, 0.5))
        # Let the updates scheduled by the sliders and inputs finish, hsv
        # can't be set while they are pending.
        self.advance_frames(5)

        # Green. The alpha is not part of hsv and is kept.
        color_picker.hsv = (1 / 3, 1, 1)
        self.assertEqual(color_picker.color[:3], [0, 1, 0])
        self.assertAlmostEqual(color_picker.color[3], 0.5, delta=1 / 255)

        # Still the same color after the sliders and inputs are updated
        self.advance_frames(5)
        self.assertEqual(color_picker.color[:3], [0, 1, 0])
        self.assertEqual(color_picker.hsv, (1 / 3, 1, 1))

    def test_set_hsv_from_constructor(self):
        color_picker = ColorPicker(hsv=(0, 1, 1))
        self.assertEqual(color_picker.color, [1, 0, 0, 1])
