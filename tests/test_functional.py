import pytest
from src.manager import Manager
from src.models import Parameters, Bill


def test_tenants_settlements_sum_equals_apartment_costs():
    manager = Manager(Parameters())
    settlement = manager.get_settlement('apart-polanka', 2025, 1)
    tenants_settlements = manager.create_tenants_settlements(settlement)

    total_tenants = sum(ts.total_due_pln for ts in tenants_settlements)

    assert len(tenants_settlements) == 3
    assert total_tenants == pytest.approx(settlement.total_due_pln)
    assert total_tenants == pytest.approx(manager.get_apartment_costs('apart-polanka', 2025, 1))


def test_settlement_integrity_with_awkward_amount():
    manager = Manager(Parameters())
    manager.bills.append(Bill(amount_pln=1000.0, date_due='2025-04-10', apartment='apart-polanka',
                              settlement_year=2025, settlement_month=3, type='rent'))
    settlement = manager.get_settlement('apart-polanka', 2025, 3)
    tenants = manager.create_tenants_settlements(settlement)
    assert sum(ts.total_due_pln for ts in tenants) == pytest.approx(1000.0)
def test_debtors():
    manager = Manager(Parameters())
    assert manager.get_debtors('apart-polanka', 2025, 1) == []      
    assert sorted(manager.get_debtors('apart-polanka', 2025, 2)) == sorted(
        ['Jan Nowak', 'Adam Kowalski', 'Ewa Adamska'])                 
    with pytest.raises(ValueError):
        manager.get_debtors('apart-polanka', 2025, 13)