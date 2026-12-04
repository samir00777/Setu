"""scroll.py - scroll up, down, left or right with the mouse wheel.

Standalone file: needs nothing except Python. Run it with:  python scroll.py
amount > 0  -> up (or right when horizontal=True)
amount < 0  -> down (or left when horizontal=True)
One unit = one wheel notch (about 3 lines in most apps). Fractions are allowed (0.5).
"""
import ctypes

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

WHEEL = 0x0800    # vertical wheel
HWHEEL = 0x1000   # horizontal wheel
NOTCH = 120       # Windows value for one wheel notch
MAX_NOTCHES = 1000  # safety limit for one call


def scroll(amount, horizontal=False, x=None, y=None):
    """Scroll `amount` notches. Windows scrolls whatever is under the cursor,
    so give x, y (or move the cursor first) to pick the window."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount != amount:
        raise TypeError("amount must be a number, got %r" % (amount,))
    if abs(amount) > MAX_NOTCHES:
        raise ValueError("amount is too large (limit %d notches)" % MAX_NOTCHES)
    if (x is None) != (y is None):
        raise ValueError("give both x and y, or neither")
    for name, value in (("x", x), ("y", y)):
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
            raise TypeError("%s must be a number, got %r" % (name, value))
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    if amount == 0:
        return
    flag = HWHEEL if horizontal else WHEEL
    user32.mouse_event(flag, 0, 0, int(amount * NOTCH) & 0xFFFFFFFF, 0)


def scroll_up(amount=3, x=None, y=None):
    scroll(abs(amount), x=x, y=y)


def scroll_down(amount=3, x=None, y=None):
    scroll(-abs(amount), x=x, y=y)


def scroll_left(amount=3, x=None, y=None):
    scroll(-abs(amount), horizontal=True, x=x, y=y)


def scroll_right(amount=3, x=None, y=None):
    scroll(abs(amount), horizontal=True, x=x, y=y)


if __name__ == "__main__":
    scroll_down(5)
    print("scrolled down 5 notches")
