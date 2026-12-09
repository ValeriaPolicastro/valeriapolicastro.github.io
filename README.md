# Valeria Policastro — Academic website

Sito accademico in inglese in Quarto, aggiornato a partire dal CV del 30/11/2026 e dalle richieste di revisione.

## Avvio

Estrai l'archivio e apri la cartella `sito-personale` in Positron o RStudio. Con Quarto installato, usa `quarto preview` per visualizzarlo e `quarto render` per generare il sito statico in `_site`. Non sono necessari pacchetti R.

## Pagine

| File | Contenuto |
|---|---|
| `index.qmd` | Home, fotografia e profilo |
| `ricerca.qmd` | Aree sintetiche, progetti, mobilità e finanziamenti |
| `pubblicazioni.qmd` | Articles (riviste e atti), capitoli e lavori in revisione |
| `didattica.qmd` | Corsi e tesi |
| `software.qmd` | Pacchetti R, loghi, documentazione e articoli |
| `collaborations.qmd` | Collaborazioni scientifiche e memberships |
| `awards.qmd` | Premi, finanziamenti, mobilità Erasmus e premio alla tesi supervisionata |
| `conferences.qmd` | Organizzazione, interventi e workshop |
| `_quarto.yml` | Menu, temi e configurazione |
| `styles.css` | Sfondo e layout responsivo, modalità chiara/scura |

## Loghi

Il logo NetMineR fornito dall’autrice è incluso localmente in `immagini/netminer.png`. Gli URL degli altri loghi disponibili sono riportati in `logo_sources.json`. I loghi remoti sono richiamati direttamente nelle pagine e richiedono Internet; non è stato possibile scaricarli in questo ambiente. In caso di mancato caricamento rimane visibile la sigla testuale. Per AISP e GNCS non è stato individuato un file autonomo affidabile: le schede usano le sigle testuali (non sono loghi ufficiali). Per salvare localmente i loghi disponibili, esegui `python download_logos.py` con connessione Internet. Lo script aggiorna le pagine e non interrompe il download se una fonte non è raggiungibile. Verificare le condizioni di utilizzo dei marchi prima della pubblicazione.

## Verifiche e pubblicazione

Il progetto contiene i sorgenti delle otto pagine del menu; le cartelle generate `_site` e `.quarto` sono escluse per evitare copie obsolete. CV e News e relativi contenuti sono stati rimossi. I dati dei manoscritti in revisione provengono dal CV e vanno verificati prima di pubblicare. Il programma ufficiale BBCC 2026 è collegato nella pagina Conferences. La sintassi Markdown/YAML e i collegamenti interni sono stati controllati; il rendering Quarto completo richiede Quarto, non presente nell'ambiente di preparazione. Per la pubblicazione vedi https://quarto.org/docs/publishing/.
