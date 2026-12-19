# Ici on importe les outils de Flask (vu dans le slide 98, 113 et 132)
from flask import Flask, render_template, request, redirect
# Ici on importe la fonction MySQL du module flaskext.mysql (vu dans le slide 98)
from flaskext.mysql import MySQL

# Ici on instancie l'application Flask (vu dans le slide 99)
app = Flask(__name__)

# Ici on cree une instance du connecteur Flask_MySQL (vu dans le slide 99)
mysql = MySQL()

# Ici on precise l'hote du serveur MySQL dans la configuration (vu dans le slide 102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
# Ici on precise le port du serveur MySQL (vu dans le slide 102)
app.config['MYSQL_DATABASE_PORT'] = 3306
# Ici on precise l'utilisateur de la base de donnees (vu dans le slide 102)
app.config['MYSQL_DATABASE_USER'] = 'root'
# Ici on precise le mot de passe de l'utilisateur (vu dans le slide 102)
app.config['MYSQL_DATABASE_PASSWORD'] = '123Rimas'
# Ici on precise le nom de la base de donnees (vu dans le slide 102)
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Ici on initialise le connecteur avec l'application Flask (vu dans le slide 100)
mysql.init_app(app)


# Ici on definit une fonction qui lit toutes les lignes de la table person (vu dans le slide 41)
def lirePersonnes():
    # Ici on ouvre la connexion a la base de donnees (vu dans le slide 103)
    conn = mysql.connect()
    # Ici on cree un curseur (vu dans le slide 103)
    cursor = conn.cursor()
    # Ici on execute une requete SQL SELECT pour lire la table (vu dans le slide 103 et le slide 46)
    cursor.execute('SELECT * FROM person')
    # Ici on recupere toutes les lignes sous forme d'un tuple de tuples (vu dans le slide 103)
    data = cursor.fetchall()
    # Ici on ferme le curseur (vu dans le slide 103)
    cursor.close()
    # Ici on retourne les lignes lues (vu dans le slide 41)
    return data


# Ici on associe la route / a la fonction index (vu dans le slide 105)
@app.route('/')
# Ici on definit la fonction index (vu dans le slide 103)
def index():
    # Ici on lit les personnes dans la base de donnees avec la fonction lirePersonnes
    data = lirePersonnes()
    # Ici on calcule le nombre de lignes avec la fonction len
    lignes = len(data)
    # Ici on calcule le total des points : somme de la 4eme colonne (index 3)
    points = sum(row[3] for row in data)
    # Ici on retourne index.html en lui passant data, lignes et points (vu dans le slide 126)
    return render_template('index.html', data=data, lignes=lignes, points=points)


# Ici on associe la route /formAdd a la fonction formAdd (vu dans le slide 105)
@app.route('/formAdd')
# Ici on definit la fonction formAdd (vu dans le slide 103)
def formAdd():
    # Ici on retourne le document formAdd.html (vu dans le slide 113)
    return render_template('formAdd.html')


# Ici on associe la route /addPerson a la fonction doAddPerson avec la methode POST (vu dans le slide 108 et le slide 132)
@app.route('/addPerson', methods=['POST'])
# Ici on definit la fonction doAddPerson (vu dans le slide 108)
def doAddPerson():
    # Ici on recupere le nom depuis l'objet form de request (vu dans le slide 108 et le slide 132)
    nom = request.form['valNom']
    # Ici on recupere le prenom (vu dans le slide 108 et le slide 132)
    prenom = request.form['valPrenom']
    # Ici on recupere les points (vu dans le slide 108 et le slide 132)
    points = request.form['valPoints']

    # Ici on se connecte a la base de donnees (vu dans le slide 109)
    conn = mysql.connect()
    # Ici on cree un curseur (vu dans le slide 109)
    cursor = conn.cursor()

    # Ici on lit le plus grand id de la table person avec la fonction max (vu dans le slide 110 et le slide 46)
    cursor.execute('SELECT max(id) FROM person')
    # Ici on recupere la valeur du max : le curseur contient un tuple de tuples (vu dans le slide 110 et le slide 28)
    max_ID = cursor.fetchall()[0][0]
    # Ici on utilise une condition if : si la table est vide, max_ID vaut None (vu dans le slide 35)
    if max_ID is None:
        # Ici on met max_ID a 0 pour que le premier id soit 1 (vu dans le slide 24)
        max_ID = 0
    # Ici on calcule le nouvel id : dernier id + 1 (vu dans le slide 110 et le slide 34)
    new_ID = max_ID + 1

    # Ici on execute la requete SQL INSERT avec les valeurs (vu dans le slide 110 et le slide 46)
    cursor.execute('INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)',
                   (new_ID, nom, prenom, points))
    # Ici on confirme la requete avec commit (vu dans le slide 110)
    conn.commit()
    # Ici on ferme le curseur (vu dans le slide 110)
    cursor.close()

    # Ici on redirige vers la page d'accueil /
    return redirect('/')


# Ici on associe la route /formUpdate a la fonction formUpdate (vu dans le slide 105)
@app.route('/formUpdate')
# Ici on definit la fonction formUpdate (vu dans le slide 103)
def formUpdate():
    # Ici on retourne le document formUpdate.html (vu dans le slide 113)
    return render_template('formUpdate.html')


# Ici on associe la route /updatePerson a la fonction doUpdatePerson avec la methode POST (vu dans le slide 111 et le slide 132)
@app.route('/updatePerson', methods=['POST'])
# Ici on definit la fonction doUpdatePerson (vu dans le slide 111)
def doUpdatePerson():
    # Ici on recupere l'id depuis l'objet form de request (vu dans le slide 132)
    id = request.form['valId']
    # Ici on recupere le nom (vu dans le slide 132)
    nom = request.form['valNom']
    # Ici on recupere le prenom (vu dans le slide 132)
    prenom = request.form['valPrenom']
    # Ici on recupere les points (vu dans le slide 132)
    points = request.form['valPoints']

    # Ici on se connecte a la base de donnees (vu dans le slide 109)
    conn = mysql.connect()
    # Ici on cree un curseur (vu dans le slide 109)
    cursor = conn.cursor()

    # Ici on execute la requete SQL UPDATE pour modifier la ligne qui a cet id (vu dans le slide 111 et le slide 46)
    cursor.execute('UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s', (nom, prenom, points, id))
    # Ici on confirme la requete avec commit (vu dans le slide 110)
    conn.commit()
    # Ici on ferme le curseur (vu dans le slide 110)
    cursor.close()

    # Ici on redirige vers la page d'accueil /
    return redirect('/')


# Ici on associe la route /formDelete a la fonction formDelete (vu dans le slide 105)
@app.route('/formDelete')
# Ici on definit la fonction formDelete (vu dans le slide 103)
def formDelete():
    # Ici on retourne le document formDelete.html (vu dans le slide 113)
    return render_template('formDelete.html')


# Ici on associe la route /deletePerson a la fonction deletePerson avec la methode POST (vu dans le slide 111 et le slide 132)
@app.route('/deletePerson', methods=['POST'])
# Ici on definit la fonction deletePerson (vu dans le slide 111)
def deletePerson():
    # Ici on recupere l'id depuis l'objet form de request (vu dans le slide 132)
    id = request.form['valId']

    # Ici on se connecte a la base de donnees (vu dans le slide 109)
    conn = mysql.connect()
    # Ici on cree un curseur (vu dans le slide 109)
    cursor = conn.cursor()

    # Ici on execute la requete SQL DELETE pour supprimer la ligne qui a cet id (vu dans le slide 111 et le slide 46)
    cursor.execute('DELETE FROM person WHERE id=%s', (id,))
    # Ici on confirme la requete avec commit (vu dans le slide 110)
    conn.commit()
    # Ici on ferme le curseur (vu dans le slide 110)
    cursor.close()

    # Ici on redirige vers la page d'accueil /
    return redirect('/')


# Ici on associe la route /dataJson a la fonction dataJson
@app.route('/dataJson')
# Ici on definit la fonction dataJson
def dataJson():
    # Ici on lit les personnes dans la base de donnees avec la fonction lirePersonnes
    data = lirePersonnes()
    # Ici on retourne dataJson.html en lui passant les donnees
    return render_template('dataJson.html', data=data)


# Ici on verifie que le fichier est execute directement (vu dans le slide 56)
if __name__ == '__main__':
    # Ici on lance le serveur Flask sur le port 5000 (vu dans le slide 89 et le slide 91)
    app.run(port=5000, debug=True)