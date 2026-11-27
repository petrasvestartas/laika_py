from .mini_test import MINI_TEST
from .mini_test import MINI_CHECK
from .mini_test import run_all


@MINI_TEST("SessionConfig", "Runtime Modification")
def test_session_config_runtime_modification():
    from laika_py import LAIKA_CONFIG
    from laika_py import SessionConfig

    LAIKA_CONFIG.reset()

    config = SessionConfig()
    other = SessionConfig()

    MINI_CHECK(not config.explode_mesh_faces)
    MINI_CHECK(config.scale_factor == 1.0)

    config.explode_mesh_faces = True
    config.scale_factor = 0.001

    MINI_CHECK(config.explode_mesh_faces)
    MINI_CHECK(config.scale_factor == 0.001)
    MINI_CHECK(not other.explode_mesh_faces)
    MINI_CHECK(other.scale_factor == 1.0)
    MINI_CHECK(not LAIKA_CONFIG.explode_mesh_faces)
    MINI_CHECK(LAIKA_CONFIG.scale_factor == 1.0)

    LAIKA_CONFIG.explode_mesh_faces = True
    LAIKA_CONFIG.scale_factor = 0.001

    MINI_CHECK(LAIKA_CONFIG.explode_mesh_faces)
    MINI_CHECK(LAIKA_CONFIG.scale_factor == 0.001)

    LAIKA_CONFIG.reset()

    MINI_CHECK(not LAIKA_CONFIG.explode_mesh_faces)
    MINI_CHECK(LAIKA_CONFIG.scale_factor == 1.0)

    config.reset()

    MINI_CHECK(not config.explode_mesh_faces)
    MINI_CHECK(config.scale_factor == 1.0)


if __name__ == "__main__":
    run_all("python")
