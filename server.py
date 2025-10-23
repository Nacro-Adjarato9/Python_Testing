import json
from flask import Flask,render_template,request,redirect,flash,url_for


# ...existing code...

def saveCompetitions(competitions):
    with open('competitions.json', 'w', encoding='utf-8') as f:
        json.dump({'competitions': competitions}, f, ensure_ascii=False, indent=4)

def loadClubs():
    with open('clubs.json') as c:
         listOfClubs = json.load(c)['clubs']
         for club in listOfClubs:
             club ['points']= int(club ['points'])
         return listOfClubs

def loadCompetitions():
    with open('competitions.json') as comps:
        listOfCompetitions = json.load(comps)['competitions']
        for competition in listOfCompetitions:
            # convertir numberplaces en entier
            competition['numberofPlaces'] = int(competition['numberOfPlaces'])
            if 'reservations' not in competition:
                competition['reservations']={}
        return listOfCompetitions

app = Flask(__name__)
app.secret_key = 'something_special'

competitions = loadCompetitions()

# ...existing code...

# Route pour consulter la liste des réservations d'un club
@app.route('/club_reservations/<club_name>')
def club_reservations(club_name):
    clubs = loadClubs()
    club = next((c for c in clubs if c['name'] == club_name), None)
    if club is None:
        flash("Club introuvable.")
        return redirect(url_for('index'))
    # Liste des compétitions réservées avec nombre de places
    reservations = []
    for comp in competitions:
        if 'reservations' in comp and club_name in comp['reservations'] and comp['reservations'][club_name] > 0:
            reservations.append({
                'competition': comp['name'],
                'places': comp['reservations'][club_name],
                'date': comp['date']
            })
    return render_template('club_reservations.html', club=club, reservations=reservations)
def saveCompetitions(competitions):
    with open('competitions.json', 'w', encoding='utf-8') as f:
        json.dump({'competitions': competitions}, f, ensure_ascii=False, indent=4)
import json
from flask import Flask,render_template,request,redirect,flash,url_for


def loadClubs():
    with open('clubs.json') as c:
         listOfClubs = json.load(c)['clubs']
         for club in listOfClubs:
             club ['points']= int(club ['points'])
         return listOfClubs


def loadCompetitions():
    with open('competitions.json') as comps:
         listOfCompetitions = json.load(comps)['competitions']
         for competition in listOfCompetitions:
             # convertir numberplaces en entier
             competition['numberofPlaces'] = int(competition['numberOfPlaces'])
             if 'reservations' not in competition:
                 competition['reservations']={}
         return listOfCompetitions

app = Flask(__name__)
app.secret_key = 'something_special'

@app.route('/reserve', methods=['POST'])
def reserve():
    clubs = loadClubs()
    club_email = request.form['email']
    comp_name = request.form['competition']
    requested_places = int(request.form['places'])

    # Trouver le club et la compétition
    club = next((c for c in clubs if c["email"] == club_email), None)
    competition = next((c for c in competitions if c["name"] == comp_name), None)

    if club is None or competition is None:
        flash("Erreur : club ou compétition invalide")
        return redirect(url_for('index'))

    # Vérifier que la demande ne dépasse pas les places disponibles
    if requested_places > competition["numberOfPlaces"]:
        flash("Erreur : pas assez de places disponibles dans cette compétition")
        return redirect(url_for('showSummary'))

    # Vérifier et initialiser les réservations pour ce club
    club_name = club["name"]
    if club_name not in competition["reservations"]:
        competition["reservations"][club_name] = 0

    total_after_request = competition["reservations"][club_name] + requested_places

    # Limite de 12 places par club
    if total_after_request > 12:
        flash("Erreur : un club ne peut pas réserver plus de 12 places pour cette compétition")
        return redirect(url_for('showSummary'))


    # Mise à jour des données
    competition["reservations"][club_name] = total_after_request
    competition["numberOfPlaces"] -= requested_places
    club['points'] -= requested_places  # déduire les points utilisés
    saveCompetitions(competitions)


    flash(f"Réservation réussie ! {club_name} a maintenant {competition['reservations'][club_name]} places réservées.")
    return redirect(url_for('showSummary'))


app = Flask(__name__)
app.secret_key = 'something_special'

competitions = loadCompetitions()


@app.route('/')
def index():
    clubs = loadClubs()
    return render_template('index.html', clubs=clubs)

@app.route('/showSummary', methods=['POST'])
def showSummary():
    clubs = loadClubs()
    email = request.form['email']
    club = next((club for club in clubs if club['email'] == email), None)  # retourne None si pas trouvé

    if club is None:
        flash("Identifiant incorrecte")  # message temporaire
        return redirect(url_for('index'))  # redirection vers la page de login (par ex. index.html)

    return render_template('welcome.html', club=club, competitions=competitions)

@app.route('/book/<competition>/<club>')
def book(competition,club):
    from datetime import datetime
    clubs = loadClubs()
    foundClub = [c for c in clubs if c['name'] == club][0]
    foundCompetition = [c for c in competitions if c['name'] == competition][0]
    # Vérifier la date de la compétition
    try:
        comp_date = datetime.strptime(foundCompetition['date'], "%Y-%m-%d %H:%M:%S")
    except Exception:
        comp_date = None
    if comp_date and comp_date < datetime.now():
        flash("Impossible de réserver : la date de cette compétition est déjà passée.")
        return render_template('welcome.html', club=foundClub, competitions=competitions)
    if foundClub and foundCompetition:
        return render_template('booking.html',club=foundClub,competition=foundCompetition)
    else:
        flash("Something went wrong-please try again")
        return render_template('welcome.html', club=club, competitions=competitions)
    


@app.route('/purchasePlaces',methods=['POST'])
def purchasePlaces():
    from datetime import datetime
    clubs = loadClubs()
    competition = [c for c in competitions if c['name'] == request.form['competition']][0]
    club = [c for c in clubs if c['name'] == request.form['club']][0]
    placesRequired = int(request.form['places'])
    # Vérifier que la date de la compétition n'est pas passée
    try:
        comp_date = datetime.strptime(competition['date'], "%Y-%m-%d %H:%M:%S")
    except Exception:
        comp_date = None
    if comp_date and comp_date < datetime.now():
        flash("Impossible de réserver : la date de cette compétition est déjà passée.")
        return render_template('welcome.html', club=club, competitions=competitions)
    # Vérifier que le club a assez de points
    if placesRequired > club['points']:
        flash("Erreur : le club n'a pas assez de points pour réserver autant de places.")
        return render_template('welcome.html', club=club, competitions=competitions)
    # Vérifier que la compétition a assez de places
    if placesRequired > competition['numberOfPlaces']:
        flash("Erreur : pas assez de places disponibles dans cette compétition.")
        return render_template('welcome.html', club=club, competitions=competitions)
    # Limite de 12 places par club pour une compétition
    club_name = club['name']
    if 'reservations' not in competition:
        competition['reservations'] = {}
    if club_name not in competition['reservations']:
        competition['reservations'][club_name] = 0
    total_after_request = competition['reservations'][club_name] + placesRequired
    if total_after_request > 12:
        flash("Erreur : un club ne peut pas réserver plus de 12 places pour cette compétition.")
        return render_template('welcome.html', club=club, competitions=competitions)
    # Mise à jour des données
    competition['reservations'][club_name] = total_after_request
    competition['numberOfPlaces'] -= placesRequired
    club['points'] -= placesRequired
    saveCompetitions(competitions)
    competitions_reservees = [(c['name'], c['reservations'][club_name]) for c in competitions if 'reservations' in c and club_name in c['reservations'] and c['reservations'][club_name] > 0]
    if competitions_reservees:
        # Affichage sous forme de matrice HTML avec 4 colonnes et nombre de places réservées
        msg = f"Réservation réussie ! {club_name} a maintenant {competition['reservations'][club_name]} places réservées. Il reste {club['points']} points au club.<br>Compétitions déjà réservées :<br>"
        msg += "<table style='margin-top:8px; border-collapse:collapse;'><tbody>"
        n_col = 4
        for i in range(0, len(competitions_reservees), n_col):
            msg += "<tr>"
            for j in range(n_col):
                idx = i + j
                if idx < len(competitions_reservees):
                    nom, nb_places = competitions_reservees[idx]
                    msg += f"<td style='background:#e0e7ff; color:#4338ca; border-radius:8px; padding:8px 16px; margin:6px; font-weight:600; box-shadow:0 2px 8px #6366f133; text-align:center; border:1px solid #c7d2fe;'>" + nom + f"<br><span style='color:#6366f1; font-size:0.98em;'>Places réservées : {nb_places}</span></td>"
                else:
                    msg += "<td style='background:none; border:none;'></td>"
            msg += "</tr>"
        msg += "</tbody></table>"
    else:
        msg = f"Réservation réussie ! {club_name} a maintenant {competition['reservations'][club_name]} places réservées. Il reste {club['points']} points au club."
    flash(msg)
    return render_template('welcome.html', club=club, competitions=competitions)



# Route publique pour afficher le tableau des points des clubs
@app.route('/points')
def points_table():
    clubs = loadClubs()
    return render_template('points_table.html', clubs=clubs)


@app.route('/logout')
def logout():
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)