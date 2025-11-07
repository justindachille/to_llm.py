## to_llm.py
Easily export files/folders to clipboard.

## Usage
```
python to_llm.py ./src README.md
```
Will recursively copy the contents of ./src + README.md to clipboard, formatted like:
```
<document>
<source>src/../../*.py</source>
(CONTENT)
</document>
...
```



```
python to_llm.py --include_diff
```
Will include changes from your current branch to main. Only usable if you are on a branch other than main.
