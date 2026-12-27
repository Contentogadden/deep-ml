def scores(movies, taste):
    meta = [sum([movies[i][j] * taste[j] for j in range(len(taste))]) for i in range(len(movies))]
    return meta