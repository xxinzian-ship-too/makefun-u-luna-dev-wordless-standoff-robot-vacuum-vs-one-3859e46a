"""Hand-written drawing helpers for the wordless standoff scene.

Small utilities shared by the render code: colour blending, soft
shadows, rounded panels and vertical gradients.  Everything here is
pure PIL geometry -- no lettering, no external assets.
"""

def clamp_channel(value):
    """Keep a single colour channel inside the 0-255 byte range."""
    return max(0, min(255, int(round(value))))


def blend_color(first, second, fraction):
    """Mix two RGB tuples; fraction 0 gives first, 1 gives second."""
    weight = max(0.0, min(1.0, float(fraction)))
    return tuple(
        clamp_channel(a + (b - a) * weight) for a, b in zip(first, second)
    )


def darken(color, amount):
    """Shade a colour toward black by amount (0-1)."""
    return blend_color(color, (0, 0, 0), amount)


def lighten(color, amount):
    """Tint a colour toward white by amount (0-1)."""
    return blend_color(color, (255, 255, 255), amount)


def vertical_gradient(draw, box, top_color, bottom_color):
    """Fill a rectangle with a smooth top-to-bottom gradient."""
    left, top, right, bottom = box
    height = max(1, bottom - top)
    for offset in range(height):
        shade = blend_color(top_color, bottom_color, offset / height)
        draw.line([(left, top + offset), (right, top + offset)], fill=shade)


def soft_shadow(draw, box, base_color, layers=5, spread=6):
    """Stack translucent-looking ellipses to fake a blurred shadow."""
    left, top, right, bottom = box
    for step in range(layers, 0, -1):
        grow = spread * step
        tone = lighten(base_color, 0.12 * step)
        draw.ellipse(
            [left - grow, top - grow // 2, right + grow, bottom + grow // 2],
            fill=tone,
        )


def rounded_panel(draw, box, radius, fill, outline=None, width=1):
    """Draw a rounded rectangle, falling back gracefully on old PIL."""
    try:
        draw.rounded_rectangle(box, radius=radius, fill=fill,
                               outline=outline, width=width)
    except AttributeError:
        draw.rectangle(box, fill=fill, outline=outline, width=width)

