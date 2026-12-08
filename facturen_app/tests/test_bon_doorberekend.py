"""Bonnen die op geen rekening staan: vergeten, al doorberekend of bewust niet.

Op de Pi stonden in december 2026 elf bonnen op geen rekening. Zeven daarvan
waren met de hand doorberekend als één regel "Materiaalkosten"; één (Action,
rookmelders, € 15,90) was echt vergeten. De app kon die twee niet uit elkaar
houden. Nu kies je per bon, en Vandaag toont alleen wat nog open is.
"""
import pytest

from conftest import facturen


@pytest.fixture
def klus(db):
    klant_id = db.execute("INSERT INTO klanten (naam) VALUES ('Lillion')").lastrowid
    klus_id = db.execute(
        """INSERT INTO klussen (naam, klant_id, uurtarief, status, gestart)
           VALUES ('Lekkage WC', ?, 60, 'afgerond', '2026-11-14')""", (klant_id,)
    ).lastrowid
    db.commit()
    return klus_id, klant_id


def _bon(db, klus_id, omschrijving="Karwei", bedrag=59.9, factuur_id=None):
    bon_id = db.execute(
        """INSERT INTO inkopen (klus_id, omschrijving, bedrag, toegevoegd, factuur_id)
           VALUES (?, ?, ?, '2026-11-14', ?)""",
        (klus_id, omschrijving, bedrag, factuur_id),
    ).lastrowid
    db.commit()
    return bon_id


def _vandaag(client):
    return client.get("/vandaag").data.decode()


def test_een_afgeronde_klus_met_een_open_bon_staat_op_vandaag(client, db, klus):
    _bon(db, klus[0], bedrag=15.9)
    _bon(db, klus[0], bedrag=44.0)
    html = _vandaag(client)
    assert "Bonnen afhandelen: Lekkage WC" in html
    assert "2 bonnen op geen rekening" in html
    assert "59,90" in html


def test_een_lopende_klus_staat_niet_op_vandaag(client, db, klus):
    """Bij een klus die nog loopt, horen open bonnen er gewoon bij."""
    db.execute("UPDATE klussen SET status='open' WHERE id=?", (klus[0],))
    db.commit()
    _bon(db, klus[0])
    assert "Bonnen afhandelen" not in _vandaag(client)


def test_een_bon_op_een_rekening_staat_niet_op_vandaag(client, db, klus, maak_factuur):
    _bon(db, klus[0], factuur_id=maak_factuur())
    assert "Bonnen afhandelen" not in _vandaag(client)


@pytest.mark.parametrize("keuze,tekst", [("al", "Al doorberekend"),
                                         ("niet", "Niet doorberekend")])
def test_een_keuze_haalt_de_bon_van_vandaag_en_staat_op_de_klus(client, post, db, klus,
                                                                keuze, tekst):
    bon_id = _bon(db, klus[0])
    antwoord = post(f"/inkoop/{bon_id}/doorberekend", {"keuze": keuze})
    assert antwoord.headers["Location"].endswith(f"/klus/{klus[0]}#inkoop-{bon_id}-tekst")
    assert db.execute("SELECT doorberekend FROM inkopen WHERE id=?",
                      (bon_id,)).fetchone()[0] == keuze
    assert "Bonnen afhandelen" not in _vandaag(client)
    pagina = client.get(f"/klus/{klus[0]}").data.decode()
    assert tekst in pagina
    assert "Weer open zetten" in pagina


def test_toch_weer_open_zetten_brengt_hem_terug(client, post, db, klus):
    bon_id = _bon(db, klus[0])
    post(f"/inkoop/{bon_id}/doorberekend", {"keuze": "al"})
    post(f"/inkoop/{bon_id}/doorberekend", {"keuze": ""})
    assert db.execute("SELECT doorberekend FROM inkopen WHERE id=?",
                      (bon_id,)).fetchone()[0] == ""
    assert "Bonnen afhandelen: Lekkage WC" in _vandaag(client)


def test_een_afgehandelde_bon_staat_niet_meer_in_het_bonnenmenu(post, db, klus):
    """Anders kan hij alsnog op een rekening en wordt hij dubbel berekend."""
    open_id = _bon(db, klus[0], omschrijving="Open bon")
    al_id = _bon(db, klus[0], omschrijving="Al gedaan")
    post(f"/inkoop/{al_id}/doorberekend", {"keuze": "al"})
    ids = [b["id"] for b in facturen.geboekte_inkopen(klant_id=klus[1])]
    assert open_id in ids
    assert al_id not in ids


def test_een_bon_op_een_rekening_kan_niet_als_doorberekend(post, db, klus, maak_factuur):
    bon_id = _bon(db, klus[0], factuur_id=maak_factuur())
    antwoord = post(f"/inkoop/{bon_id}/doorberekend", {"keuze": "al"},
                    follow_redirects=True)
    assert "staat al op een rekening" in antwoord.data.decode()
    assert db.execute("SELECT doorberekend FROM inkopen WHERE id=?",
                      (bon_id,)).fetchone()[0] == ""


def test_een_onbekende_keuze_wordt_geweigerd(post, db, klus):
    bon_id = _bon(db, klus[0])
    assert post(f"/inkoop/{bon_id}/doorberekend", {"keuze": "misschien"}).status_code == 400


def test_de_kluspagina_biedt_de_drie_keuzes(client, db, klus):
    bon_id = _bon(db, klus[0])
    pagina = client.get(f"/klus/{klus[0]}").data.decode()
    assert f'href="/nieuw?bon={bon_id}&klant={klus[1]}"' in pagina
    assert ">Afhandelen</summary>" in pagina
    assert 'class="menu-item">Al doorberekend</button>' in pagina
    assert 'class="menu-item">Niet doorberekenen</button>' in pagina


def test_bij_een_lopende_klus_staat_er_geen_afhandelknop(client, db, klus):
    db.execute("UPDATE klussen SET status='open' WHERE id=?", (klus[0],))
    db.commit()
    _bon(db, klus[0])
    assert ">Afhandelen</summary>" not in client.get(f"/klus/{klus[0]}").data.decode()


def test_op_rekening_zetten_geeft_de_bon_mee_aan_het_formulier(client, db, klus):
    bon_id = _bon(db, klus[0])
    pagina = client.get(f"/nieuw?bon={bon_id}&klant={klus[1]}").data.decode()
    assert f'id="vooraf-bon" value="{bon_id}"' in pagina
    assert f'data-inkoop="{bon_id}"' in pagina


def test_een_bon_parameter_die_geen_getal_is_doet_niets(client, klus):
    pagina = client.get("/nieuw?bon=1%22onzin").data.decode()
    assert 'id="vooraf-bon" value=""' in pagina
