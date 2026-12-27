def match(taste, movie):
    meta = [movie[i] * taste[i] for i in range(len(movie))]
    return sum(meta)