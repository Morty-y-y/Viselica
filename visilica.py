from random import*

common_english_words_600 = ["about", "above", "across", "after", "again", "against", "ago", "air", "all", "almost","alone", "along", "already", "also", "always", "among", "amount", "an", "and", "animal","another", "answer", "any", "anything", "appear", "apple", "area", "arm", "around", "arrive","art", "as", "ask", "at", "away", "baby", "back", "bad", "bag", "ball","bank", "base", "be", "beautiful", "because", "become", "bed", "before", "begin", "behind","believe", "bell", "belong", "below", "beside", "best", "better", "between", "big", "bird","black", "blue", "boat", "body", "book", "both", "box", "boy", "break", "bring","brother", "build", "bus", "business", "but", "buy", "by", "call", "came", "can","car", "card", "care", "carry", "case", "cat", "catch", "cause", "center", "certain","chair", "chance", "change", "child", "children", "city", "class", "clean", "clear", "clock","close", "clothes", "cloud", "coffee", "cold", "color", "come", "company", "complete", "computer","condition", "consider", "contain", "continue", "control", "cook", "cool", "corner", "could", "country","course", "cover", "create", "cross", "cry", "cup", "cut", "dance", "dark", "day","dead", "deal", "death", "decide", "deep", "describe", "desk", "develop", "die", "difference","different", "difficult", "dinner", "direction", "discover", "discuss", "do", "doctor", "dog", "door","down", "draw", "dream", "dress", "drink", "drive", "drop", "dry", "during", "each","ear", "early", "earth", "east", "easy", "eat", "education", "effect", "effort", "egg","eight", "either", "electric", "else", "end", "energy", "enjoy", "enough", "enter", "entire","environment", "equal", "especially", "even", "evening", "event", "ever", "every", "everyone", "everything","example", "experience", "eye", "face", "fact", "fall", "family", "far", "fast", "father","fear", "feel", "feeling", "few", "field", "fight", "figure", "fill", "film", "final","find", "fine", "finger", "finish", "fire", "first", "fish", "five", "floor", "flower","fly", "food", "foot", "for", "force", "forest", "forget", "form", "four", "free","friend", "from", "front", "full", "fun", "future", "game", "garden", "gas", "general", "get", "girl", "give", "glass", "go", "god", "gold", "good", "government", "great","green", "ground", "group", "grow", "guess", "gun", "guy", "hair", "half", "hand","happen", "happy", "hard", "hat", "have", "he", "head", "health", "hear", "heart","heat", "heavy", "help", "her", "here", "herself", "high", "him", "himself", "his","history", "hit", "hold", "home", "hope", "horse", "hospital", "hot", "hotel", "hour","house", "how", "however", "huge", "human", "hundred", "husband", "i", "ice", "idea","if", "important", "in", "include", "increase", "indeed", "information", "inside", "instead", "interest","into", "is", "it", "its", "itself", "job", "join", "jump", "just", "keep","key", "kid", "kill", "kind", "king", "kitchen", "knee", "know", "knowledge", "land","language", "large", "last", "late", "laugh", "law", "lay", "lead", "learn", "least","leave", "left", "leg", "less", "let", "letter", "level", "lie", "life", "light","like", "line", "list", "listen", "little", "live", "long", "look", "lose", "lot","love", "low", "machine", "main", "make", "man", "many", "market", "matter", "may","maybe", "me", "mean", "measure", "media", "medical", "meet", "meeting", "member", "memory","mention", "message", "method", "middle", "might", "mile", "milk", "million", "mind", "minute","miss", "moment", "money", "month", "more", "morning", "most", "mother", "mouth", "move","movie", "mr", "mrs", "much", "music", "must", "my", "name", "nation", "nature","near", "necessary", "need", "network", "never", "new", "news", "next", "nice", "night","no", "noise", "none", "nor", "north", "nose", "not", "note", "nothing", "notice","now", "number", "occur", "of", "off", "offer", "office", "often", "oh", "oil","ok", "old", "on", "once", "one", "only", "open", "operation", "or", "order","organization", "other", "our", "out", "outside", "over", "own", "page", "pain", "paint","pair", "paper", "parent", "park", "part", "party", "pass", "past", "pay", "peace","people", "per", "perfect", "perhaps", "period", "person", "phone", "photo", "pick", "picture","piece", "place", "plan", "plant", "play", "player", "pm", "point", "police", "policy","poor", "popular", "position", "possible", "post", "power", "practice", "prepare", "present", "president","press", "pressure", "pretty", "price", "private", "problem", "process", "produce", "product", "program","project", "property", "protect", "prove", "provide", "public", "pull", "purpose", "push", "put","quality", "question", "quick", "quite", "race", "radio", "rain", "raise", "range", "rate","rather", "reach", "read", "ready", "real", "reality", "really", "reason", "receive", "recent","record", "red", "reduce", "region", "relate", "relationship", "remain", "remember", "remove", "report","represent", "require", "research", "resource", "respect", "respond", "response", "rest", "result", "return","rich", "right", "ring", "rise", "river", "road", "rock", "role", "room", "rule","run", "safe", "same", "save", "say", "school", "science", "sea", "season", "seat","second", "see", "seem", "self", "sell", "send", "sense", "serve", "service", "set","seven", "several", "sex", "shake", "share", "she", "ship", "shoe", "shoot", "shop","short", "should", "show", "side", "sight", "sign", "simple", "since", "sing", "single","sister", "sit", "site", "situation", "six", "size", "skill", "skin", "sky", "sleep","small", "smile", "so", "social", "society", "some", "somebody", "someone", "something", "son","song", "soon", "sort", "sound", "source", "south", "space", "speak", "special", "specific","speech", "speed", "spend", "sport", "spring", "staff", "stage", "stand", "star", "start","state", "station", "stay", "step", "still", "stock", "stone", "stop", "store", "story","street", "strong", "student", "study", "stuff", "style", "subject", "such", "sudden", "summer","sun", "support", "sure", "surface", "system", "table", "take", "talk", "task", "tax","tea", "teach", "team", "technology", "television", "tell", "ten", "test", "than", "thank","that", "the", "their", "them", "then", "there", "these", "they", "thing", "think","third", "this", "those", "though", "thought", "three", "through", "throw", "thus", "time","to", "today", "together", "too", "top", "total", "touch", "toward", "town", "trade","train", "travel", "tree", "trip", "true", "try", "turn", "tv", "two", "type","under", "understand", "unit", "until", "up", "upon", "us", "use", "usually", "value","various", "very", "view", "village", "visit", "voice", "wait", "walk", "wall", "want","war", "warm", "was", "watch", "water", "way", "we", "wear", "week", "weight","well", "west", "what", "when", "where", "whether", "which", "while", "white", "who","whole", "whom", "whose", "why", "wide", "wife", "will", "win", "wind", "window","winter", "wish", "with", "within", "without", "woman", "women", "wonder", "word", "work","world", "would", "write", "wrong", "yard", "year", "yes", "yet", "you", "young","your", "yourself"]

def binary_search(arr,item):
    low=0
    high=len(arr)-1

    while low<=high:
        mid=(low+high)//2
        guess=arr[mid]
        if guess==item:
            return mid
        elif guess<item:
            low=mid+1
        else:
            high=mid-1
    return 0

def game(answer, result, att):
    s=""
    res=list(result)
    if att<=4:
        simbol_index=enter(answer)
        if simbol_index!=0:
            res[simbol_index]=answer[simbol_index]
            for i in res:
                s+=i
            if s==answer:
                return "you win"
            print(s)
            return game(answer,s,att)
        print("Oops... Try again")
        att+=1
        print(result)
        return game(answer,result,att)
    return "GAME OVER"

def enter(answer):
    item=str(input("Enter simbol: "))
    return binary_search(list(answer),item)

Answer = common_english_words_600[randint(0, 600)]
first=Answer[0]+"*"*(len(Answer)-1)
print(Answer,first)
print(game(list(Answer), first,0))