#include <iostream>
#include <string>
#include <map>
using namespace std;

// naive O(n^2) compressed suffix tree
struct Node
{
    int start, end;          // edge label is text[start..end)
    int suffixIndex;         // only for leaves
    map<char, Node *> children;

    Node(int s, int e, int idx)
    {
        start = s;
        end = e;
        suffixIndex = idx;
    }
};

string text;
Node *root;

void insertSuffix(int idx)
{
    Node *cur = root;
    int i = idx;
    int n = text.length();

    while (i < n)
    {
        char c = text[i];
        if (cur->children.find(c) == cur->children.end())
        {
            // no edge starting with c, add a new leaf
            cur->children[c] = new Node(i, n, idx);
            return;
        }

        Node *next = cur->children[c];
        int j = next->start;
        while (j < next->end && i < n && text[j] == text[i])
        {
            i++;
            j++;
        }

        if (j == next->end)
        {
            // matched the whole edge, move down
            cur = next;
        }
        else
        {
            // mismatch in the middle of the edge, split it
            Node *mid = new Node(next->start, j, -1);
            cur->children[c] = mid;
            next->start = j;
            mid->children[text[j]] = next;
            mid->children[text[i]] = new Node(i, n, idx);
            return;
        }
    }
}

void buildTree()
{
    root = new Node(0, 0, -1);
    for (int i = 0; i < text.length(); i++)
        insertSuffix(i);
}

void display(Node *node, int level)
{
    for (map<char, Node *>::iterator it = node->children.begin(); it != node->children.end(); it++)
    {
        Node *ch = it->second;
        for (int k = 0; k < level; k++)
            cout << "    ";
        cout << text.substr(ch->start, ch->end - ch->start);
        if (ch->suffixIndex != -1)
            cout << " [" << ch->suffixIndex << "]";
        cout << endl;
        display(ch, level + 1);
    }
}

bool search(string pat)
{
    Node *cur = root;
    int i = 0;
    while (i < pat.length())
    {
        if (cur->children.find(pat[i]) == cur->children.end())
            return false;
        Node *next = cur->children[pat[i]];
        int j = next->start;
        while (j < next->end && i < pat.length())
        {
            if (text[j] != pat[i])
                return false;
            i++;
            j++;
        }
        cur = next;
    }
    return true;
}

int main()
{
    cout << "Enter the string: ";
    cin >> text;
    text += "$";

    buildTree();
    cout << "\nSuffix tree (leaf number = starting index of suffix):" << endl;
    display(root, 0);

    int q;
    string pat;
    cout << "\nEnter number of patterns to search: ";
    cin >> q;
    while (q--)
    {
        cout << "Enter pattern: ";
        cin >> pat;
        if (search(pat))
            cout << pat << " is a substring" << endl;
        else
            cout << pat << " is not a substring" << endl;
    }
    return 0;
}
