"""Een PDF of foto opent in een nieuw tabblad, zodat je lijst blijft openstaan.

Tot 2.12.0 werd het in de zijbalk van Home Assistant een download, omdat een
nieuw venster daar de cookie van Ingress niet had. Die zijbalk is weg; de oude
kop mag daarom niets meer veranderen.
"""
# De kop die de zijbalk van Home Assistant meestuurde.
OUDE_ZIJBALK = {
    "HTTP_X_INGRESS_PATH": "/api/hassio_ingress/abc123",
    "REMOTE_ADDR": "172.30.32.2",
}


def paginas_met_een_pdf_link(maak_factuur, maak_offerte, db):
    """De pagina's waar een PDF, offerte of foto vanaf te openen is."""
    factuur_id = maak_factuur()
    maak_offerte()
    klant_id = db.execute("INSERT INTO klanten (naam) VALUES ('Jan Jansen')").lastrowid
    db.execute("UPDATE facturen SET klant_id=? WHERE id=?", (klant_id, factuur_id))
    db.commit()
    return ["/", "/offertes", f"/klant/{klant_id}"]


def test_een_pdf_opent_in_een_nieuw_tabblad(client, maak_factuur, maak_offerte, db):
    for pad in paginas_met_een_pdf_link(maak_factuur, maak_offerte, db):
        for extra in ({}, OUDE_ZIJBALK):
            inhoud = client.get(pad, environ_overrides=extra).data.decode()
            assert 'target="_blank"' in inhoud, (pad, extra)
            assert 'rel="noopener"' in inhoud, (pad, extra)


def test_een_foto_bij_een_klus_opent_ook_in_een_nieuw_tabblad(client, db):
    klus_id = db.execute(
        """INSERT INTO klussen (naam, uurtarief, gestart)
           VALUES ('Vloer reinigen', 47.5, '2026-08-10')""").lastrowid
    inkoop_id = db.execute(
        """INSERT INTO inkopen (klus_id, omschrijving, bedrag, toegevoegd)
           VALUES (?, 'Vloer voor het reinigen', 0, '2026-08-10')""",
        (klus_id,)).lastrowid
    db.execute(
        """INSERT INTO bijlagen (klus_id, bestand, naam, toegevoegd, inkoop_id)
           VALUES (?, 'foto.png', 'Vloer voor het reinigen.png', '2026-08-10', ?)""",
        (klus_id, inkoop_id))
    db.commit()

    assert 'target="_blank"' in client.get(f"/klus/{klus_id}").data.decode()


def test_bekijken_blijft_bekijken_ook_met_de_oude_zijbalk_kop(client, maak_factuur,
                                                              maak_offerte):
    """In de zijbalk werd het vroeger een download. Dat mag niet terugkomen."""
    for url in (f"/factuur/{maak_factuur()}/bekijk", f"/offerte/{maak_offerte()}/bekijk"):
        for extra in ({}, OUDE_ZIJBALK):
            antwoord = client.get(url, environ_overrides=extra)
            assert antwoord.status_code == 200, url
            assert antwoord.headers["Content-Disposition"].startswith("inline"), (url, extra)
