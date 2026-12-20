# Running on a schedule

```
*/30 * * * * cd /opt/trello-board && .venv/bin/python trello_board.py >> logs/run.log 2>&1
```
