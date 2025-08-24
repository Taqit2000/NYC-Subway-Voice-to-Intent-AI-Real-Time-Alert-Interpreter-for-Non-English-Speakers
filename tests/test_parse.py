from src.parse_intent import parse_transcript

samples = [
    "Ladies and gentlemen, we are being held momentarily by the train's dispatcher due to train traffic ahead of us. This is a downtown 6 train.",
    "This Q train is running via the R line between Canal St and DeKalb Av due to track maintenance.",
    "Last stop on this train. This Brooklyn-bound F train will terminate at Jay St-MetroTech due to a sick passenger."
]

for s in samples:
    print(parse_transcript(s))
