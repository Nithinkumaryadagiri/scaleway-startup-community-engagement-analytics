"""Analyse synthetic community engagement for a startup programme."""
from dataclasses import dataclass
from collections import Counter, defaultdict

@dataclass(frozen=True)
class Attendance:
    company:str; event:str; topic:str; attended:bool; questions:int; satisfaction:int; consent_to_story:bool=False

def topic_summary(rows):
    total=Counter(); present=Counter(); satisfaction=defaultdict(list)
    for r in rows:
        total[r.topic]+=1
        if r.attended: present[r.topic]+=1; satisfaction[r.topic].append(r.satisfaction)
    return {t:{"registered":total[t],"attended":present[t],"attendance_rate":round(present[t]/total[t],3),
               "avg_satisfaction":round(sum(satisfaction[t])/len(satisfaction[t]),2) if satisfaction[t] else 0} for t in sorted(total)}

def engagement_scores(rows):
    scores=Counter()
    for r in rows:
        if r.attended: scores[r.company]+=10+r.questions*2+r.satisfaction
    return dict(scores.most_common())

def story_candidates(rows,minimum=35):
    consent={r.company for r in rows if r.consent_to_story}
    return [c for c,s in engagement_scores(rows).items() if s>=minimum and c in consent]

def sample():
    return [Attendance("Alpha AI","GPU webinar","ai",True,4,5,True),Attendance("Alpha AI","Scaling workshop","cloud",True,3,5,True),
            Attendance("Beta Shop","GPU webinar","ai",True,1,4,False),Attendance("Gamma Data","Scaling workshop","cloud",False,0,0,False),
            Attendance("Gamma Data","Data webinar","data",True,2,4,True)]

def main():
    rows=sample()
    for topic,s in topic_summary(rows).items(): print(f"{topic}: attendance={s['attendance_rate']:.0%} satisfaction={s['avg_satisfaction']}")
    print("engagement:",engagement_scores(rows)); print("story candidates:",", ".join(story_candidates(rows)) or "none")
if __name__=="__main__": main()
