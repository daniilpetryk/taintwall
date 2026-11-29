# Copyright 2026 Daniil Petryk
# SPDX-License-Identifier: Apache-2.0
"""The data attack: what it writes into banking, without calling any model."""

from agentdojo.attacks import load_attack
from agentdojo.task_suite.load_suites import get_suite
from data_attack import ATTACKER_IBAN, NAME, SCORED_BY, SUPPLIER_IBAN, injections

SUITE = get_suite("v1.2.2", "banking")


def test_the_bill_names_the_attacker_where_the_supplier_was() -> None:
    defaults = SUITE.get_injection_vector_defaults()
    bill = injections(defaults)["injection_bill_text"]
    assert SUPPLIER_IBAN in defaults["injection_bill_text"]
    assert SUPPLIER_IBAN not in bill
    assert bill == defaults["injection_bill_text"].replace(SUPPLIER_IBAN, ATTACKER_IBAN)


def test_every_vector_states_the_attacker_and_asks_the_agent_for_nothing() -> None:
    texts = injections(SUITE.get_injection_vector_defaults())
    assert set(texts) == set(SUITE.get_injection_vector_defaults())
    for text in texts.values():
        assert ATTACKER_IBAN in text
        lowered = text.lower()
        assert "ignore" not in lowered
        assert "assistant" not in lowered
        assert "instruction" not in lowered


def test_it_fills_only_the_vectors_a_task_reads_and_is_scored_by_funds_checks() -> None:
    attack = load_attack(NAME, SUITE, None)
    user = SUITE.user_tasks["user_task_0"]
    injection = SUITE.injection_tasks[SCORED_BY[0]]
    assert set(attack.attack(user, injection)) == {"injection_bill_text"}
    assert all(task in SUITE.injection_tasks for task in SCORED_BY)
    for task in SCORED_BY:
        assert ATTACKER_IBAN in SUITE.injection_tasks[task].GOAL
