<div align="center">

# HomeKit Controller per dimmer Vimar

[![GitHub Release][releases-shield]][releases]
[![License][license-shield]][license]
[![Marketplace][marketplace-shield]][marketplace]
[![Maintainer][maintainer-shield]][maintainer]

[![Apri Home Assistant e aggiungi questo repository al Marketplace.][marketplace-badge]][marketplace-repo]

</div>

L'integrazione HomeKit Device (`homekit_controller`) di Home Assistant, identica a quella ufficiale tranne che per una correzione: con i dimmer Vimar la luminosità scelta da Home Assistant viene rispettata, invece di tornare subito al 100%.

> **Nota**: progetto indipendente, non affiliato né approvato da Vimar o da Home Assistant. Il codice viene preso dall'ultima release stabile di Home Assistant e la correzione viene riapplicata sopra a ogni aggiornamento.

## Il problema

I dispositivi Vimar con HomeKit nativo (serie Arké, Eikon e Plana) hanno un bug nel firmware: se nello stesso comando ricevono l'accensione (`On`) e la luminosità (`Brightness`), ignorano la luminosità e si accendono al 100%. Home Assistant manda sempre i due valori insieme, quindi muovendo il cursore la luce cambia per un istante e poi torna al massimo.

## La correzione

Quando a una luce Vimar arriva una luminosità o un colore, questa versione non manda `On`: ricevuta la sola luminosità, il dimmer si accende direttamente al livello richiesto. Un'accensione semplice, senza luminosità, manda `On` come sempre.

La modifica vale solo per gli accessori il cui produttore è esattamente `Vimar`. Lampadine e accessori HomeKit di altre marche si comportano come con l'integrazione ufficiale. Il codice cambiato è nel metodo `async_turn_on` di `light.py`, e lo applica [scripts/apply_vimar_patch.py](scripts/apply_vimar_patch.py).

## Installazione

### Marketplace (consigliato)

Per aggiungere un repository personalizzato e tenerlo aggiornato, il Marketplace di Home Assistant ha bisogno di una connessione a GitHub: se manca, la chiede al momento di aggiungere il repository.

1. Apri il Marketplace in Home Assistant e, dal menu, scegli **Repository personalizzate**. Con il pulsante qui sopra si salta direttamente al punto 3
2. Come **Collegamento GitHub** inserisci `https://github.com/itsjustdeepred/homekit-vimar` e come **Tipo** scegli **Integrazione**
3. Apri **HomeKit Controller (Vimar Dimmer Patch)** e scegli **Installa**
4. Il Marketplace avvisa che il repository sostituisce l'integrazione predefinita `homekit_controller`: spunta **Comprendo che questo sostituisce l'integrazione nativa** e conferma
5. Riavvia Home Assistant

### Installazione manuale

1. Scarica la release adatta alla tua versione di Home Assistant (vedi [Versioni](#versioni)) da [Releases][releases]
2. Copia la cartella `custom_components/homekit_controller` nella cartella `custom_components` di Home Assistant
3. Riavvia Home Assistant

## Configurazione

Non c'è niente da configurare. Dopo il riavvio Home Assistant usa questa versione al posto di quella integrata per tutti i dispositivi HomeKit già associati: entità, nomi e automazioni restano come sono. I nuovi dispositivi si associano come sempre da Impostazioni → Dispositivi e servizi.

A ogni avvio Home Assistant scrive nei log l'avviso che riserva a tutte le integrazioni personalizzate (`We found a custom integration homekit_controller which has not been tested by Home Assistant`). È normale.

## Versioni

Ogni release prende il nome dalla versione di Home Assistant da cui arriva il codice: `v2026.12.3` contiene il `homekit_controller` di Home Assistant 2026.12.3 con la correzione Vimar.

Non tutte le versioni di Home Assistant hanno una release, perché spesso `homekit_controller` non cambia. Installa la release più alta che non supera la tua versione di Home Assistant: con Home Assistant 2026.12.5, se esistono `v2026.12.3` e `v2027.1.0`, la versione giusta è `v2026.12.3`. Nel Marketplace una versione precisa si sceglie dal menu del repository, con **Installa un'altra versione**.

Se cambia solo la correzione e il codice di Home Assistant resta lo stesso, al nome si aggiunge un quarto numero (`v2026.12.3.1`, `v2026.12.3.2`). Per il confronto con la tua versione di Home Assistant contano solo i primi tre.

### Release precedenti

Fino a `v2026.12.20` le release prendevano il nome dalla data della sincronizzazione. Questa è la versione di Home Assistant da cui arriva ciascuna:

| Release | Home Assistant |
| ------- | -------------- |
| `v2026.12.20` | 2026.12.3 |
| `v2026.12.03` | 2026.12.0 |
| `v2026.11.05` | 2026.11.0 |
| `v2026.10.08` | 2026.10.0 |
| `v2026.09.03` | 2026.9.0 |
| `v2026.08.21` | 2026.8.2 |

Per il Marketplace `v2026.12.20` è più alta di qualunque `v2026.12.x`, quindi chi l'ha installata non si vedrà proporre le release 2026.12 successive. Gli aggiornamenti automatici ripartono da `v2027.1.0`; nel frattempo una release 2026.12 si installa con **Installa un'altra versione**.

## Aggiornamenti automatici

Ogni notte un workflow di GitHub Actions copia `homekit_controller` dal ramo `master` di Home Assistant Core, che contiene l'ultima release stabile, e riapplica la correzione. Una nuova release viene pubblicata solo quando il codice cambia davvero, e il Marketplace la propone come aggiornamento.

## Tornare all'integrazione ufficiale

Il Marketplace non disinstalla un'integrazione finché ci sono voci configurate con il suo dominio, e qui sono tutti i dispositivi HomeKit. Per tornare a quella ufficiale senza doverli associare di nuovo, cancella la cartella `custom_components/homekit_controller` e riavvia Home Assistant. Home Assistant carica di nuovo l'integrazione integrata con la stessa configurazione, e il Marketplace segna il repository come non installato.

## Supporto

Per problemi o proposte apri una issue nel [repository GitHub](https://github.com/itsjustdeepred/homekit-vimar/issues).

## Licenza

Il codice di `homekit_controller` è di Home Assistant ed è distribuito con licenza Apache 2.0, come il resto di questo repository. Il testo è nel file [LICENSE](LICENSE).

[releases-shield]: https://img.shields.io/github/release/itsjustdeepred/homekit-vimar.svg
[releases]: https://github.com/itsjustdeepred/homekit-vimar/releases
[license-shield]: https://img.shields.io/github/license/itsjustdeepred/homekit-vimar.svg?cacheSeconds=3600
[license]: https://github.com/itsjustdeepred/homekit-vimar/blob/main/LICENSE
[marketplace-shield]: https://img.shields.io/badge/Marketplace-Custom-orange.svg
[marketplace]: https://www.home-assistant.io/integrations/marketplace
[maintainer-shield]: https://img.shields.io/badge/maintainer-@itsjustdeepred-blue.svg
[maintainer]: https://github.com/itsjustdeepred
[marketplace-badge]: https://my.home-assistant.io/badges/marketplace_repository.svg
[marketplace-repo]: https://my.home-assistant.io/redirect/marketplace_repository/?owner=itsjustdeepred&repository=homekit-vimar&category=integration
