import pytest
import game.jianzi as mod

CASES = [
    ("jnz_foot_sweep", (1,)),
    ("jnz_instep_manifold", (1,)),
    ("jnz_feather_area", (1,)),
    ("jnz_kick_seq", (1,)),
    ("jnz_shuttle_reset", (1,)),
    ("jnz_air_sample", (1,)),
    ("load_jianzi", (1,)),
    ("build_jianzi", (1,)),
    ("step_jianzi", (1,)),
    ("validate_jianzi", (1,)),
    ("metrics_jianzi", (1,)),
    ("audit_jianzi", (1,)),
    ("fallback_jianzi", (1,)),
    ("determinism_jianzi", (1,)),
    ("replay_jianzi", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
