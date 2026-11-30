import sys
sys.path.insert(0, "../Models")

import novel

class novelController:
    def getNovels():
        novels = []
        
        for i in range(0,10):
            novels.append(novel(f"Title: {i}"))
        
        return novels