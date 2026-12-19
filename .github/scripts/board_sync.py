#!/usr/bin/env python3
"""Two-way sync between Normandy's `aidlc::` state labels and the project board's Status field.

Labels are Normandy's state; the board mirrors them. For every open issue carrying an `aidlc::`
label, the most recent change wins: a label changed after the card moved sets the card, and a card
moved after the label changed sets the label - but only for moves listed in BOARD_MOVES. A card
moved anywhere else is put back to match its label, because only Normandy makes those moves.

Environment: GH_TOKEN (repo + project scopes), REPO (owner/name), PROJECT_OWNER, PROJECT_NUMBER,
optional ISSUE (sync just that issue, label -> board), optional BOARD_MOVES ("all" or
"from>to,from>to"; default: the human's own moves).
"""
import json
import os
import sys
import urllib.request

PREFIX = "aidlc::"
DEFAULT_MOVES = ("backlog>ready-for-construction,ready-for-construction>backlog,"
                 "blocked>ready-for-construction,blocked>backlog")


def gql(query, **variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {os.environ['GH_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request) as response:
        answer = json.load(response)
    if answer.get("errors"):
        sys.exit(f"board-sync: {answer['errors']}")
    return answer["data"]


def project():
    owner, number = os.environ["PROJECT_OWNER"], int(os.environ["PROJECT_NUMBER"])
    data = gql("""query($o:String!,$n:Int!){user(login:$o){projectV2(number:$n){id
        field(name:"Status"){... on ProjectV2SingleSelectField{id options{id name}}}}}}""", o=owner, n=number)
    found = data["user"]["projectV2"]
    return found["id"], found["field"]["id"], {o["name"]: o["id"] for o in found["field"]["options"]}


def issues(repo, only=None):
    owner, name = repo.split("/")
    query = """query($o:String!,$r:String!,$after:String){repository(owner:$o,name:$r){
      issues(first:50,after:$after,states:OPEN){pageInfo{hasNextPage endCursor} nodes{id number
        labels(first:30){nodes{id name}}
        timelineItems(last:50,itemTypes:[LABELED_EVENT,UNLABELED_EVENT]){nodes{
          ... on LabeledEvent{createdAt label{name}} ... on UnlabeledEvent{createdAt label{name}}}}
        projectItems(first:10){nodes{id project{id}
          fieldValueByName(name:"Status"){... on ProjectV2ItemFieldSingleSelectValue{name updatedAt}}}}}}}}"""
    after = None
    while True:
        page = gql(query, o=owner, r=name, after=after)["repository"]["issues"]
        for issue in page["nodes"]:
            if only is None or issue["number"] == only:
                yield issue
        if not page["pageInfo"]["hasNextPage"]:
            return
        after = page["pageInfo"]["endCursor"]


def label_ids(repo):
    owner, name = repo.split("/")
    data = gql("""query($o:String!,$r:String!){repository(owner:$o,name:$r){
        labels(first:100,query:"aidlc"){nodes{id name}}}}""", o=owner, r=name)
    return {l["name"]: l["id"] for l in data["repository"]["labels"]["nodes"]}


def set_status(project_id, field_id, item_id, option_id):
    gql("""mutation($p:ID!,$i:ID!,$f:ID!,$v:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,
        itemId:$i,fieldId:$f,value:{singleSelectOptionId:$v}}){projectV2Item{id}}}""",
        p=project_id, i=item_id, f=field_id, v=option_id)


def main():
    repo = os.environ["REPO"]
    only = int(os.environ["ISSUE"]) if os.environ.get("ISSUE") else None
    moves = os.environ.get("BOARD_MOVES") or DEFAULT_MOVES
    allowed = None if moves == "all" else {tuple(m.split(">")) for m in moves.split(",") if m}
    project_id, field_id, options = project()
    labels = label_ids(repo)
    for issue in issues(repo, only):
        states = [l["name"][len(PREFIX):] for l in issue["labels"]["nodes"] if l["name"].startswith(PREFIX)]
        if len(states) != 1:
            continue  # no Normandy state, or a board mid-move; Normandy's doctor reports the latter
        label_state = states[0]
        label_at = max((e["createdAt"] for e in issue["timelineItems"]["nodes"]
                        if e and e["label"]["name"].startswith(PREFIX)), default="")
        item = next((i for i in issue["projectItems"]["nodes"] if i["project"]["id"] == project_id), None)
        if item is None:
            item_id = gql("""mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c})
                {item{id}}}""", p=project_id, c=issue["id"])["addProjectV2ItemById"]["item"]["id"]
            status, status_at = None, ""
        else:
            item_id = item["id"]
            value = item["fieldValueByName"] or {}
            status, status_at = value.get("name"), value.get("updatedAt", "")
        if status == label_state:
            continue
        board_newer = status is not None and only is None and status_at > label_at
        if board_newer and status in options and (allowed is None or (label_state, status) in allowed):
            new = [l["id"] for l in issue["labels"]["nodes"] if not l["name"].startswith(PREFIX)]
            gql("""mutation($i:ID!,$l:[ID!]!){updateIssue(input:{id:$i,labelIds:$l}){issue{id}}}""",
                i=issue["id"], l=new + [labels[PREFIX + status]])
            print(f"#{issue['number']}: board moved {label_state} -> {status}; label set")
        else:
            set_status(project_id, field_id, item_id, options[label_state])
            why = "board move not allowed, card put back" if board_newer else "label changed"
            print(f"#{issue['number']}: {why}; status {status} -> {label_state}")


if __name__ == "__main__":
    main()
