# Pokémon Type Prediction (Gen 1)
Collected stats for the first 151 Pokémon from PokéAPI, explored them
with pandas, and tested whether base stats can predict a Pokémon's type.

## Steps
1. collect_data.py: pulls stats from PokéAPI into pokemon.csv
2. explore.py: type counts, average stats per type, correlations
3. train-model.py: Random Forest predicting type1 from six stats

## Result
Mean 5-fold cross-validation accuracy: 0.19
Baseline (always guessing the most common type): 0.2
Base stats alone do not predict type. The model scores about the same
as guessing, because there are 15 types and only 151 Pokémon, and
type is not determined by stats.


![Feature importance](feature_importance.png)
The six stats contribute almost equally, and none predicts type well on its own.

## Run
pip install requests pandas scikit-learn
python collect_data.py   (once)
python explore.py
python train-model.py

Data source: PokéAPI (pokeapi.co)
