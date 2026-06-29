import csv
leaderboardfile='leaderboard.csv'

class Leaderboard():
    def import_csv(leaderboardfile):
        tab=[]
        with open(leaderboardfile) as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                tab.append(row)
        return tab

    def add_to_csv(opt1):
        actuator=False
        for dico in leaderboard:
            if dico["Username"]==opt1:
                dico["Victories"]=int(dico["Victories"])+1
                actuator=True
        if not actuator :
            leaderboard.append({'Username':opt1,'Victories':1})

    def export_csv(file,table):
        with open(file, 'w', newline='') as csvfile:
            champs = table[0].keys()
            writer = csv.DictWriter(csvfile, champs)
            writer.writeheader()
            writer.writerows(table)

leaderboard = Leaderboard.import_csv(leaderboardfile)
Leaderboard.add_to_csv("James")
Leaderboard.export_csv(leaderboardfile, leaderboard)