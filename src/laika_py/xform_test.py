import math
from .mini_test import MINI_TEST
from .mini_test import MINI_CHECK
from .mini_test import run_all
from .tolerance import TOLERANCE
from .tolerance import PI


@MINI_TEST("Xform", "Constructor")
def test_xform_constructor():
    from laika_py import Xform
    from laika_py import Point

    x = Xform()
    m00 = x.m[0]
    m11 = x.m[5]
    m22 = x.m[10]
    m33 = x.m[15]
    is_id = x.is_identity()
    xfrom = Xform.from_matrix([1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 5.0, 10.0, 15.0, 1.0])

    xset = Xform()
    xset[1, 3] = 7.0

    xstr = str(x)
    xrepr = repr(x)
    xcopy = x.duplicate()
    xother = Xform()

    t = Xform.translation(10.0, 0.0, 0.0)
    s = Xform.scale_xyz(2.0, 1.0, 1.0)
    combined = t * s
    p = Point(1.0, 0.0, 0.0)
    result = p.transformed(combined)

    t2 = Xform.translation(10.0, 0.0, 0.0)
    t2 *= s
    result2 = p.transformed(t2)

    MINI_CHECK(x.name == "my_xform")
    MINI_CHECK(x.guid != "")
    MINI_CHECK(m00 == 1.0 and m11 == 1.0 and m22 == 1.0 and m33 == 1.0)
    MINI_CHECK(is_id)
    MINI_CHECK(xfrom.m[12] == 5.0 and xfrom.m[13] == 10.0 and xfrom.m[14] == 15.0)
    MINI_CHECK(xfrom[0, 3] == 5.0 and xset.m[13] == 7.0)
    MINI_CHECK(
        xstr
        == "[1.000000, 0.000000, 0.000000, 0.000000]\n[0.000000, 1.000000, 0.000000, 0.000000]\n[0.000000, 0.000000, 1.000000, 0.000000]\n[0.000000, 0.000000, 0.000000, 1.000000]"
    )
    MINI_CHECK(xrepr == f"Xform(my_xform, {x.guid[:8]})")
    MINI_CHECK(xcopy == x and xcopy.guid != x.guid)
    MINI_CHECK(xother == x)
    MINI_CHECK(xfrom != x)
    MINI_CHECK(result[0] == 12.0 and result[1] == 0.0 and result[2] == 0.0)
    MINI_CHECK(result2[0] == 12.0 and result2[1] == 0.0 and result2[2] == 0.0)


@MINI_TEST("Xform", "From Axes")
def test_xform_from_axes():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector

    xf = Xform.from_axes(Vector(0, 1, 0), Vector(-1, 0, 0), Vector(0, 0, 1))
    p = Point(1, 2, 3).transformed(xf)

    MINI_CHECK(TOLERANCE.is_point_close(p, Point(-2, 1, 3)))


@MINI_TEST("Xform", "Translation")
def test_xform_translation():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    xf = Xform.translation(1.5, 1.0, 0.5)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(0.5, 0, -0.5)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(2.5, 0, -0.5)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(2.5, 2, -0.5)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(0.5, 2, -0.5)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(0.5, 0, 1.5)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(2.5, 0, 1.5)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(2.5, 2, 1.5)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(0.5, 2, 1.5)))


@MINI_TEST("Xform", "Rotation X")
def test_xform_rotation_x():
    import math
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    s = math.sqrt(2.0)
    xf = Xform.rotation_x(PI / 4.0)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1, 0, -s)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1, 0, -s)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(1, s, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-1, s, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1, -s, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1, -s, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(1, 0, s)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-1, 0, s)))


@MINI_TEST("Xform", "Rotation Y")
def test_xform_rotation_y():
    import math
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    s = math.sqrt(2.0)
    xf = Xform.rotation_y(PI / 4.0)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-s, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(0, -1, -s)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(0, 1, -s)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-s, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(0, -1, s)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(s, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(s, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(0, 1, s)))


@MINI_TEST("Xform", "Rotation Z")
def test_xform_rotation_z():
    import math
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    s = math.sqrt(2.0)
    xf = Xform.rotation_z(PI / 4.0)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(0, -s, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(s, 0, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(0, s, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-s, 0, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(0, -s, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(s, 0, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(0, s, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-s, 0, 1)))


@MINI_TEST("Xform", "Rotation Axis")
def test_xform_rotation_axis():
    import math
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point
    from laika_py import Vector

    t = 1.0 / 3.0
    k = 2.0 / math.sqrt(3.0)
    axis = Vector(1.0, 1.0, 1.0)
    xf = Xform.rotation(axis, 2.0 * PI / 4.0)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1, -1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(-t, -t + k, -t - k)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(t - k, t + k, t)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-t - k, -t, -t + k)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-t + k, -t - k, -t)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(t + k, t, t - k)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(1, 1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(t, t - k, t + k)))
    MINI_CHECK(Xform.rotation(Vector.zero(), PI / 3.0).is_identity())


@MINI_TEST("Xform", "Rotation Around Line")
def test_xform_rotation_around_line():
    import math
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point
    from laika_py import Line

    s = math.sqrt(2.0)
    line = Line(-1.0, -1.0, -1.0, -1.0, -1.0, 1.0)
    xf = Xform.rotation_around_line(line, PI / 4.0)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1, -1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(s - 1, s - 1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(-1, 2 * s - 1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-s - 1, s - 1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1, -1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(s - 1, s - 1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(-1, 2 * s - 1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-s - 1, s - 1, 1)))


@MINI_TEST("Xform", "Change Basis")
def test_xform_change_basis():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point
    from laika_py import Vector

    o0 = Point(0, 0, 0)
    x0 = Vector(1, 0, 0)
    y0 = Vector(0, 1, 0)
    z0 = Vector(0, 0, 1)
    o1 = Point(0.5, -1.0, 0.5)
    x1 = Vector(1.2, 0.0, 0.0)
    y1 = Vector(0.3, -1.0, -0.15)
    z1 = Vector(0.0, 0.0, 1.1)
    xf = Xform.change_basis(o0, x0, y0, z0, o1, x1, y1, z1)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1, 0, -0.45)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1.4, 0, -0.45)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(2, -2, -0.75)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-0.4, -2, -0.75)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1, 0, 1.75)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1.4, 0, 1.75)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(2, -2, 1.45)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-0.4, -2, 1.45)))


@MINI_TEST("Xform", "From Change Of Basis")
def test_xform_from_change_of_basis():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Polyline

    rect0 = Polyline(
        [
            Point(0.0, 0.0, 0.0),
            Point(2.0, 0.0, 0.0),
            Point(2.0, 3.0, 0.0),
            Point(0.0, 3.0, 0.0),
        ]
    )
    rect1 = Polyline([Point(0.0, 0.0, 4.0)])
    xf = Xform.from_change_of_basis(rect0, rect1)

    MINI_CHECK(TOLERANCE.is_close(xf.m[12], 1.0))
    MINI_CHECK(TOLERANCE.is_close(xf.m[13], 1.5))
    MINI_CHECK(TOLERANCE.is_close(xf.m[14], 2.0))


@MINI_TEST("Xform", "Plane To Plane")
def test_xform_plane_to_plane():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point
    from laika_py import Vector
    from laika_py import Plane

    pf = Plane(Point(0, 0, 0), Vector(1, 0, 0), Vector(0, 1, 0))
    pt = Plane(Point(2, 0, 0), Vector(0, 1, 0), Vector(-1, 0, 0))
    xf = Xform.plane_to_plane(pf, pt)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(1, 1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1, -1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(3, -1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(3, 1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(1, 1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1, -1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(3, -1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(3, 1, 1)))


@MINI_TEST("Xform", "World To Frame")
def test_xform_world_to_frame():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector

    origin = Point(1.0, 2.0, 3.0)
    x_axis = Vector(0.0, 1.0, 0.0)
    y_axis = Vector(0.0, 0.0, 1.0)
    z_axis = Vector(1.0, 0.0, 0.0)
    xf = Xform.world_to_frame(origin, x_axis, y_axis, z_axis)
    p = Point(1.0, 4.0, 6.0).transformed(xf)

    MINI_CHECK(TOLERANCE.is_close(p[0], 2.0))
    MINI_CHECK(TOLERANCE.is_close(p[1], 3.0))
    MINI_CHECK(TOLERANCE.is_close(p[2], 0.0))


@MINI_TEST("Xform", "Frame To World")
def test_xform_frame_to_world():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector

    origin = Point(1.0, 2.0, 3.0)
    x_axis = Vector(0.0, 1.0, 0.0)
    y_axis = Vector(0.0, 0.0, 1.0)
    z_axis = Vector(1.0, 0.0, 0.0)
    xf = Xform.frame_to_world(origin, x_axis, y_axis, z_axis)
    p = Point(2.0, 3.0, 0.0).transformed(xf)

    MINI_CHECK(TOLERANCE.is_close(p[0], 1.0))
    MINI_CHECK(TOLERANCE.is_close(p[1], 4.0))
    MINI_CHECK(TOLERANCE.is_close(p[2], 6.0))


@MINI_TEST("Xform", "To Frame")
def test_xform_to_frame():
    from laika_py import Xform
    from laika_py import Plane
    from laika_py import Point
    from laika_py import Vector

    frame = Plane(Point(1, 2, 3), Vector(0, 1, 0), Vector(-1, 0, 0))
    xf = Xform.to_frame(frame)
    px = Point(1, 0, 0).transformed(xf)
    py = Point(0, 1, 0).transformed(xf)

    MINI_CHECK(TOLERANCE.is_point_close(px, Point(1, 3, 3)))
    MINI_CHECK(TOLERANCE.is_point_close(py, Point(0, 2, 3)))


@MINI_TEST("Xform", "Scale XYZ")
def test_xform_scale_xyz():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    xf = Xform.scale_xyz(1.5, 1.2, 1.8)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1.5, -1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1.5, -1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(1.5, 1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-1.5, 1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1.5, -1.2, 1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1.5, -1.2, 1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(1.5, 1.2, 1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-1.5, 1.2, 1.8)))


@MINI_TEST("Xform", "Scale Uniform")
def test_xform_scale_uniform():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    c = Point(0, 0, 0)
    xf = Xform.scale_uniform(c, 2.0)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-2, -2, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(2, -2, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(2, 2, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-2, 2, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-2, -2, 2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(2, -2, 2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(2, 2, 2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-2, 2, 2)))


@MINI_TEST("Xform", "Scale Non Uniform")
def test_xform_scale_non_uniform():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    c = Point(0, 0, 0)
    xf = Xform.scale_non_uniform(c, 1.5, 1.2, 1.8)
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1.5, -1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1.5, -1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(1.5, 1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-1.5, 1.2, -1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1.5, -1.2, 1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1.5, -1.2, 1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(1.5, 1.2, 1.8)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-1.5, 1.2, 1.8)))


@MINI_TEST("Xform", "Axis Rotation")
def test_xform_axis_rotation():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector

    xf = Xform.axis_rotation(90.0, Vector(0, 0, 1), True)
    p = Point(1, 0, 0).transformed(xf)

    MINI_CHECK(TOLERANCE.is_point_close(p, Point(0, 1, 0)))


@MINI_TEST("Xform", "Look At Right Handed")
def test_xform_look_at_right_handed():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point
    from laika_py import Vector

    eye = Point(0, 3, 0)
    target = Point(0, 0, 0)
    xf = Xform.look_at_right_handed(eye, target, Vector(0, 0, 1))
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(1, -1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(-1, -1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(-1, -1, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(1, -1, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(1, 1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(-1, 1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(-1, 1, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(1, 1, -2)))


@MINI_TEST("Xform", "Look To Right Handed")
def test_xform_look_to_right_handed():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point
    from laika_py import Vector

    eye = Point(0, 3, 0)
    direction = Vector(0, -1, 0)
    xf = Xform.look_to_right_handed(eye, direction, Vector(0, 0, 1))
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(1, -1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(-1, -1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(-1, -1, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(1, -1, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(1, 1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(-1, 1, -4)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(-1, 1, -2)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(1, 1, -2)))


@MINI_TEST("Xform", "Perspective")
def test_xform_perspective():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    t = 1.0 / 3.0
    view = Xform.translation(0, 0, -2)
    proj = Xform.perspective(PI / 2.0, 1.0, 1.0, 3.0)
    xf = proj * view
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-t, -t, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(t, -t, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(t, t, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-t, t, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(1, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-1, 1, 0)))


@MINI_TEST("Xform", "Orthographic")
def test_xform_orthographic():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    view = Xform.translation(0, 0, -2)
    proj = Xform.orthographic(-1.0, 1.0, -1.0, 1.0, 1.0, 3.0)
    xf = proj * view
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(xf).to_vertices_and_faces()[0]

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1, -1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1, -1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(1, 1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-1, 1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(1, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-1, 1, 0)))


@MINI_TEST("Xform", "Project To Plane")
def test_xform_project_to_plane():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector
    from laika_py import Plane
    from laika_py import Polyline

    plane = Plane(Point(0, 0, 0), Vector(1, 0, 0), Vector(0, 1, 0))
    shift = Xform.translation(0, 0, 1)
    proj = Xform.project_to_plane(plane)
    xf = proj * shift
    outline = Polyline(
        [
            Point(-1, -1, -1).transformed(xf),
            Point(1, -1, -1).transformed(xf),
            Point(1, 1, -1).transformed(xf),
            Point(-1, 1, -1).transformed(xf),
            Point(-1, -1, -1).transformed(xf),
        ]
    )
    points = outline.get_points()

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(1, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-1, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1, -1, 0)))


@MINI_TEST("Xform", "Project To Plane By Axis")
def test_xform_project_to_plane_by_axis():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector
    from laika_py import Plane
    from laika_py import Polyline

    plane = Plane(Point(0, 0, 0), Vector(1, 0, 0), Vector(0, 1, 0))
    direction = Vector(1, 0, 1)
    shift = Xform.translation(0, 0, 1)
    proj = Xform.project_to_plane_by_axis(plane, direction)
    xf = proj * shift
    outline = Polyline(
        [
            Point(-1, -1, 1).transformed(xf),
            Point(1, -1, -1).transformed(xf),
            Point(1, 1, -1).transformed(xf),
            Point(-1, 1, 1).transformed(xf),
            Point(-1, -1, 1).transformed(xf),
        ]
    )
    points = outline.get_points()

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-3, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1, -1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(1, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-3, 1, 0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-3, -1, 0)))


@MINI_TEST("Xform", "Transform Point")
def test_xform_transform_point():
    from laika_py import Xform
    from laika_py import Point

    t = Xform.translation(10.0, 20.0, 30.0)
    s = Xform.scale_xyz(2.0, 3.0, 4.0)
    composite = t * s
    p = composite.transform_point(Point(1.0, 1.0, 1.0))

    pr = Xform.identity()
    pr.m[0] = 1.2
    pr.m[5] = 0.8
    pr.m[10] = 1.1
    pr.m[14] = 0.5
    pr.m[11] = -1.0
    pr.m[15] = 0.0
    q = pr.transform_point(Point(1.0, 1.0, 2.0))

    MINI_CHECK(TOLERANCE.is_point_close(p, Point(12.0, 23.0, 34.0)))
    MINI_CHECK(TOLERANCE.is_point_close(q, Point(-0.6, -0.4, -1.35)))


@MINI_TEST("Xform", "Transform Vector")
def test_xform_transform_vector():
    from laika_py import Xform
    from laika_py import Vector

    t = Xform.translation(10.0, 20.0, 30.0)
    s = Xform.scale_xyz(2.0, 3.0, 4.0)
    composite = t * s
    v = composite.transform_vector(Vector(1.0, 1.0, 1.0))
    r = Xform.rotation_z(90.0, True)
    u = r.transform_vector(Vector.x_axis())

    MINI_CHECK(TOLERANCE.is_vector_close(v, Vector(2.0, 3.0, 4.0)))
    MINI_CHECK(TOLERANCE.is_vector_close(u, Vector.y_axis()))


@MINI_TEST("Xform", "Transform Points")
def test_xform_transform_points():
    from laika_py import Xform
    from laika_py import Point

    xf = Xform.translation(10.0, 20.0, 30.0) * Xform.scale_xyz(2.0, 3.0, 4.0)
    coords = [1.0, 1.0, 1.0, -1.0, 0.5, 2.0]
    xf.transform_points(coords)

    pr = Xform.identity()
    pr.m[11] = -1.0
    pr.m[15] = 0.0
    projective = [1.0, 1.0, 2.0, 3.0, 4.0, 0.0]
    pr.transform_points(projective)

    near = Xform.identity()
    near.m[15] = 1e-11
    tiny = [1.0, 2.0, 3.0]
    near.transform_points(tiny)
    p_tiny = Point(1.0, 2.0, 3.0).transformed(near)
    q_tiny = near.transform_point(Point(1.0, 2.0, 3.0))

    many = [0.0] * 3000
    for i in range(len(many)):
        many[i] = 0.5 * float(i) - 400.0
    many_affine = list(many)
    many_projective = list(many)
    xf.transform_points(many_affine)
    pr.transform_points(many_projective)
    same = True
    for i in range(0, len(many), 3):
        p = Point(many[i], many[i + 1], many[i + 2])
        same = same and TOLERANCE.is_point_close(Point(many_affine[i], many_affine[i + 1], many_affine[i + 2]), xf.transform_point(p))
        same = same and TOLERANCE.is_point_close(Point(many_projective[i], many_projective[i + 1], many_projective[i + 2]), p.transformed(pr))

    empty = []
    xf.transform_points(empty)

    MINI_CHECK(TOLERANCE.is_point_close(Point(coords[0], coords[1], coords[2]), Point(12.0, 23.0, 34.0)))
    MINI_CHECK(TOLERANCE.is_point_close(Point(coords[3], coords[4], coords[5]), Point(8.0, 21.5, 38.0)))
    MINI_CHECK(TOLERANCE.is_point_close(Point(projective[0], projective[1], projective[2]), Point(-0.5, -0.5, -1.0)))
    MINI_CHECK(TOLERANCE.is_point_close(Point(projective[3], projective[4], projective[5]), Point(3.0, 4.0, 0.0)))
    MINI_CHECK(tiny[0] == p_tiny[0] and tiny[1] == p_tiny[1] and tiny[2] == p_tiny[2])
    MINI_CHECK(tiny[0] == q_tiny[0] and tiny[1] == q_tiny[1] and tiny[2] == q_tiny[2])
    MINI_CHECK(TOLERANCE.is_close(tiny[0], 1e11))
    MINI_CHECK(same)
    MINI_CHECK(len(empty) == 0)


@MINI_TEST("Xform", "Transform Vectors")
def test_xform_transform_vectors():
    from laika_py import Xform
    from laika_py import Vector

    xf = Xform.translation(10.0, 20.0, 30.0) * Xform.scale_xyz(2.0, 3.0, 4.0)
    coords = [1.0, 1.0, 1.0, 0.0, -1.0, 0.5]
    xf.transform_vectors(coords)
    v = xf.transform_vector(Vector(0.0, -1.0, 0.5))

    empty = []
    xf.transform_vectors(empty)

    MINI_CHECK(TOLERANCE.is_vector_close(Vector(coords[0], coords[1], coords[2]), Vector(2.0, 3.0, 4.0)))
    MINI_CHECK(TOLERANCE.is_vector_close(Vector(coords[3], coords[4], coords[5]), v))
    MINI_CHECK(len(empty) == 0)


@MINI_TEST("Xform", "Transform Normals")
def test_xform_transform_normals():
    from laika_py import Xform
    from laika_py import Vector

    xf = Xform.translation(10.0, 20.0, 30.0) * Xform.scale_xyz(2.0, 1.0, 1.0)
    coords = [1.0, 1.0, 0.0, 0.0, 0.0, 3.0]
    xf.transform_normals(coords)
    tangent = xf.transform_vector(Vector(1.0, -1.0, 0.0))
    normal = Vector(coords[0], coords[1], coords[2])

    mirror = Xform.scale_xyz(-1.0, 1.0, 1.0)
    mirrored = [1.0, 0.0, 0.0]
    mirror.transform_normals(mirrored)

    empty = []
    xf.transform_normals(empty)

    MINI_CHECK(TOLERANCE.is_vector_close(normal, Vector(1.0, 2.0, 0.0).normalized()))
    MINI_CHECK(TOLERANCE.is_close(normal.dot(tangent), 0.0))
    MINI_CHECK(TOLERANCE.is_vector_close(Vector(coords[3], coords[4], coords[5]), Vector(0.0, 0.0, 1.0)))
    MINI_CHECK(TOLERANCE.is_vector_close(Vector(mirrored[0], mirrored[1], mirrored[2]), Vector(-1.0, 0.0, 0.0)))
    MINI_CHECK(len(empty) == 0)


@MINI_TEST("Xform", "World To Frame Points")
def test_xform_world_to_frame_points():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector
    from laika_py import Plane

    frame = Plane(Point(1.0, 2.0, 3.0), Vector(0.0, 1.0, 0.0), Vector(0.0, 0.0, 1.0))
    coords = [1.0, 4.0, 6.0, 1.0, 2.0, 3.0]
    Xform.world_to_frame_points(frame, coords)
    xf = Xform.world_to_frame(frame.origin, frame.x_axis, frame.y_axis, frame.z_axis)
    p = Point(1.0, 4.0, 6.0).transformed(xf)

    empty = []
    Xform.world_to_frame_points(frame, empty)

    MINI_CHECK(TOLERANCE.is_point_close(Point(coords[0], coords[1], coords[2]), Point(2.0, 3.0, 0.0)))
    MINI_CHECK(TOLERANCE.is_point_close(Point(coords[0], coords[1], coords[2]), p))
    MINI_CHECK(TOLERANCE.is_point_close(Point(coords[3], coords[4], coords[5]), Point(0.0, 0.0, 0.0)))
    MINI_CHECK(len(empty) == 0)


@MINI_TEST("Xform", "Frame To World Points")
def test_xform_frame_to_world_points():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector
    from laika_py import Plane

    frame = Plane(Point(1.0, 2.0, 3.0), Vector(0.0, 1.0, 0.0), Vector(0.0, 0.0, 1.0))
    coords = [2.0, 3.0, 0.0, 0.0, 0.0, 0.0]
    Xform.frame_to_world_points(frame, coords)
    roundtrip = list(coords)
    Xform.world_to_frame_points(frame, roundtrip)

    empty = []
    Xform.frame_to_world_points(frame, empty)

    MINI_CHECK(TOLERANCE.is_point_close(Point(coords[0], coords[1], coords[2]), Point(1.0, 4.0, 6.0)))
    MINI_CHECK(TOLERANCE.is_point_close(Point(coords[3], coords[4], coords[5]), Point(1.0, 2.0, 3.0)))
    MINI_CHECK(TOLERANCE.is_point_close(Point(roundtrip[0], roundtrip[1], roundtrip[2]), Point(2.0, 3.0, 0.0)))
    MINI_CHECK(len(empty) == 0)


@MINI_TEST("Xform", "Transform Geometry")
def test_xform_transform_geometry():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector
    from laika_py import Line
    from laika_py import Plane
    from laika_py import Polyline

    t = Xform.translation(10.0, 20.0, 30.0)
    pt = Point(1.0, 2.0, 3.0)
    pt_transformed = pt.transformed(t)
    v = Vector(1.0, 0.0, 0.0)
    v_transformed = v.transformed(t)
    ln = Line(0.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    ln_transformed = ln.transformed(t)
    pl = Plane(Point(0.0, 0.0, 0.0), Vector(1.0, 0.0, 0.0), Vector(0.0, 1.0, 0.0))
    pl_transformed = pl.transformed(t)
    poly = Polyline([Point(0.0, 0.0, 0.0), Point(1.0, 0.0, 0.0), Point(1.0, 1.0, 0.0)])
    points = poly.transformed(t).get_points()

    MINI_CHECK(TOLERANCE.is_point_close(pt_transformed, Point(11.0, 22.0, 33.0)))
    MINI_CHECK(
        v_transformed[0] == 1.0 and v_transformed[1] == 0.0 and v_transformed[2] == 0.0
    )
    MINI_CHECK(
        ln_transformed[0] == 10.0
        and ln_transformed[1] == 20.0
        and ln_transformed[2] == 30.0
    )
    MINI_CHECK(
        ln_transformed[3] == 11.0
        and ln_transformed[4] == 20.0
        and ln_transformed[5] == 30.0
    )
    MINI_CHECK(TOLERANCE.is_point_close(pl_transformed.origin, Point(10.0, 20.0, 30.0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(10.0, 20.0, 30.0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(11.0, 20.0, 30.0)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(11.0, 21.0, 30.0)))


@MINI_TEST("Xform", "Inverse")
def test_xform_inverse():
    from laika_py import Xform
    from laika_py import Mesh
    from laika_py import Point

    t = Xform.translation(1.0, 0.5, 0.5)
    s = Xform.scale_xyz(1.5, 1.2, 1.3)
    composite = t * s
    inv = composite.inverse()
    mesh = Mesh.create_box(2, 2, 2)
    points = mesh.transformed(composite).transformed(inv).to_vertices_and_faces()[0]

    p = Xform.identity()
    p.m[0] = 1.2
    p.m[5] = 0.8
    p.m[10] = 1.1
    p.m[14] = 0.5
    p.m[11] = -1.0
    p.m[15] = 0.0
    pinv = p.inverse()
    prod = p * pinv

    MINI_CHECK(TOLERANCE.is_point_close(points[0], Point(-1, -1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[1], Point(1, -1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[2], Point(1, 1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[3], Point(-1, 1, -1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[4], Point(-1, -1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[5], Point(1, -1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[6], Point(1, 1, 1)))
    MINI_CHECK(TOLERANCE.is_point_close(points[7], Point(-1, 1, 1)))
    MINI_CHECK(prod.is_identity())


@MINI_TEST("Xform", "To Cols")
def test_xform_to_cols():
    from laika_py import Xform

    xf = Xform.translation(1.0, 2.0, 3.0)
    cols = xf.to_cols()

    MINI_CHECK(TOLERANCE.is_close(cols[0][0], 1.0))
    MINI_CHECK(TOLERANCE.is_close(cols[1][1], 1.0))
    MINI_CHECK(TOLERANCE.is_close(cols[2][2], 1.0))
    MINI_CHECK(TOLERANCE.is_close(cols[3][3], 1.0))
    MINI_CHECK(TOLERANCE.is_close(cols[3][0], 1.0))
    MINI_CHECK(TOLERANCE.is_close(cols[3][1], 2.0))
    MINI_CHECK(TOLERANCE.is_close(cols[3][2], 3.0))


@MINI_TEST("Xform", "Uniform Scale")
def test_xform_uniform_scale():
    from laika_py import Xform

    MINI_CHECK(TOLERANCE.is_close(Xform.scale_xyz(2.0, 2.0, 2.0).uniform_scale(), 2.0))
    MINI_CHECK(
        TOLERANCE.is_close(Xform.translation(1.0, 2.0, 3.0).uniform_scale(), 1.0)
    )


@MINI_TEST("Xform", "Interpolate")
def test_xform_interpolate():
    from laika_py import Xform

    a = Xform.identity()
    b = Xform.translation(2.0, 4.0, 6.0) * Xform.rotation_z(PI / 2.0)
    half = Xform.interpolate(a, b, 0.5)
    scaled = Xform.interpolate(a, Xform.scale_xyz(3.0, 3.0, 3.0), 0.5)
    c = math.cos(PI / 4.0)

    MINI_CHECK(
        TOLERANCE.is_close(half.m[12], 1.0)
        and TOLERANCE.is_close(half.m[13], 2.0)
        and TOLERANCE.is_close(half.m[14], 3.0)
    )
    MINI_CHECK(
        TOLERANCE.is_close(half.m[0], c)
        and TOLERANCE.is_close(half.m[1], c)
        and TOLERANCE.is_close(half.m[2], 0.0)
    )
    MINI_CHECK(Xform.interpolate(a, b, 0.0) == a)
    MINI_CHECK(Xform.interpolate(a, b, 1.0) == b)
    MINI_CHECK(TOLERANCE.is_close(scaled.m[0], 2.0))


@MINI_TEST("Xform", "Eye")
def test_xform_eye():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector

    view = Xform.look_at_right_handed(
        Point(1.0, 2.0, 5.0), Point(0.0, 0.0, 0.0), Vector(0.0, 1.0, 0.0)
    )
    perspective = Xform.perspective(PI / 2.0, 1.0, 1.0, 10.0) * view
    orthographic = Xform.orthographic(-2.0, 2.0, -1.0, 1.0, 1.0, 10.0) * view

    MINI_CHECK(TOLERANCE.is_point_close(perspective.eye(), Point(1.0, 2.0, 5.0)))
    MINI_CHECK(orthographic.eye().distance(Point(0.0, 0.0, 0.0)) > 1.0e8)


@MINI_TEST("Xform", "Ortho Half Height")
def test_xform_ortho_half_height():
    from laika_py import Xform
    from laika_py import Point
    from laika_py import Vector

    view = Xform.look_at_right_handed(
        Point(1.0, 2.0, 5.0), Point(0.0, 0.0, 0.0), Vector(0.0, 1.0, 0.0)
    )
    perspective = Xform.perspective(PI / 2.0, 1.0, 1.0, 10.0) * view
    orthographic = Xform.orthographic(-2.0, 2.0, -1.0, 1.0, 1.0, 10.0) * view

    MINI_CHECK(TOLERANCE.is_close(perspective.ortho_half_height(), 0.0))
    MINI_CHECK(TOLERANCE.is_close(orthographic.ortho_half_height(), 1.0))


@MINI_TEST("Xform", "Json Roundtrip")
def test_xform_json_roundtrip():
    from laika_py import Xform
    from pathlib import Path

    xform = Xform.translation(1.0, 2.0, 3.0)
    xform.name = "test_xform"

    filename = Path(__file__).resolve().parents[2] / "serialization" / "test_xform.json"
    xform.file_json_dump(filename)

    loaded = Xform.file_json_load(filename)
    parsed = Xform.file_json_loads(xform.file_json_dumps())

    MINI_CHECK(loaded.name == "test_xform")
    MINI_CHECK(loaded.guid == xform.guid)
    MINI_CHECK(loaded == xform)
    MINI_CHECK(parsed == xform and parsed.guid == xform.guid)
    MINI_CHECK(
        TOLERANCE.is_close(loaded.m[12], 1.0) and TOLERANCE.is_close(loaded.m[13], 2.0)
    )
    MINI_CHECK(
        TOLERANCE.is_close(loaded.m[14], 3.0) and TOLERANCE.is_close(loaded.m[15], 1.0)
    )


@MINI_TEST("Xform", "Protobuf Roundtrip")
def test_xform_protobuf_roundtrip():
    from laika_py import Xform
    from pathlib import Path

    xform = Xform.translation(1.0, 2.0, 3.0)
    xform.name = "test_xform_proto"

    guid = xform.guid
    filename = Path(__file__).resolve().parents[2] / "serialization" / "test_xform.bin"
    xform.pb_dump(filename)

    loaded = Xform.pb_load(filename)
    converted = Xform.from_proto(xform.to_proto())

    MINI_CHECK(loaded.name == "test_xform_proto")
    MINI_CHECK(loaded.guid == guid)
    MINI_CHECK(loaded == xform)
    MINI_CHECK(converted == xform and converted.guid == guid)
    MINI_CHECK(
        TOLERANCE.is_close(loaded.m[12], 1.0) and TOLERANCE.is_close(loaded.m[13], 2.0)
    )
    MINI_CHECK(
        TOLERANCE.is_close(loaded.m[14], 3.0) and TOLERANCE.is_close(loaded.m[15], 1.0)
    )


if __name__ == "__main__":
    run_all("python")
