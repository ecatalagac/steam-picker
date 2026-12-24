import glob

games = []

#r"C:\Program Files (x86)\Steam\steamapps\appmanifest_3527290.acf"
def get_value(path, key):
    f = open(path)
    for line in f:
        if '"'+key+'"' in line:
            text = line.split('"')
            return text[3]

def get_play(game):
    return game["lastPlayed"]

for path in glob.glob(r"C:\Program Files (x86)\Steam\steamapps\appmanifest_*.acf"):
    name = get_value(path, "name")
    lastPlayed = int(get_value(path, "LastPlayed"))
    if name != "Steamworks Common Redistributables":
        game = {"name": name, "lastPlayed": lastPlayed}
        games.append(game)
games.sort(key=get_play)
if games[0]["lastPlayed"] == 0:
    print(f"You've never played {games[0]['name']} or you've just reinstalled it")
else:
    print(f"You've played {games[0]['name']} the least")