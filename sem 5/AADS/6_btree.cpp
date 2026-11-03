#include <iostream>
using namespace std;

const int T = 3;   // minimum degree

class BTreeNode
{
public:
    int keys[2 * T - 1];
    BTreeNode *child[2 * T];
    int n;
    bool leaf;

    BTreeNode(bool isLeaf)
    {
        leaf = isLeaf;
        n = 0;
        for (int i = 0; i < 2 * T; i++)
            child[i] = NULL;
    }

    void traverse()
    {
        int i;
        for (i = 0; i < n; i++)
        {
            if (!leaf)
                child[i]->traverse();
            cout << keys[i] << " ";
        }
        if (!leaf)
            child[i]->traverse();
    }

    BTreeNode *search(int k)
    {
        int i = 0;
        while (i < n && k > keys[i])
            i++;
        if (i < n && keys[i] == k)
            return this;
        if (leaf)
            return NULL;
        return child[i]->search(k);
    }

    // split the full child y = child[i]
    void splitChild(int i, BTreeNode *y)
    {
        BTreeNode *z = new BTreeNode(y->leaf);
        z->n = T - 1;

        for (int j = 0; j < T - 1; j++)
            z->keys[j] = y->keys[j + T];

        if (!y->leaf)
        {
            for (int j = 0; j < T; j++)
                z->child[j] = y->child[j + T];
        }
        y->n = T - 1;

        for (int j = n; j >= i + 1; j--)
            child[j + 1] = child[j];
        child[i + 1] = z;

        for (int j = n - 1; j >= i; j--)
            keys[j + 1] = keys[j];
        keys[i] = y->keys[T - 1];
        n++;
    }

    void insertNonFull(int k)
    {
        int i = n - 1;
        if (leaf)
        {
            while (i >= 0 && keys[i] > k)
            {
                keys[i + 1] = keys[i];
                i--;
            }
            keys[i + 1] = k;
            n++;
        }
        else
        {
            while (i >= 0 && keys[i] > k)
                i--;
            if (child[i + 1]->n == 2 * T - 1)
            {
                splitChild(i + 1, child[i + 1]);
                if (keys[i + 1] < k)
                    i++;
            }
            child[i + 1]->insertNonFull(k);
        }
    }
};

class BTree
{
    BTreeNode *root;

public:
    BTree() { root = NULL; }

    void traverse()
    {
        if (root != NULL)
            root->traverse();
        cout << endl;
    }

    BTreeNode *search(int k)
    {
        if (root == NULL)
            return NULL;
        return root->search(k);
    }

    void insert(int k)
    {
        if (root == NULL)
        {
            root = new BTreeNode(true);
            root->keys[0] = k;
            root->n = 1;
        }
        else if (root->n == 2 * T - 1)
        {
            BTreeNode *s = new BTreeNode(false);
            s->child[0] = root;
            s->splitChild(0, root);
            int i = 0;
            if (s->keys[0] < k)
                i++;
            s->child[i]->insertNonFull(k);
            root = s;
        }
        else
            root->insertNonFull(k);
    }
};

int main()
{
    BTree t;
    int choice, x;
    cout << "B-Tree with minimum degree " << T << endl;
    do
    {
        cout << "\n1. Insert\n2. Search\n3. Display\n4. Exit\nEnter choice: ";
        cin >> choice;
        switch (choice)
        {
        case 1:
            cout << "Enter key: ";
            cin >> x;
            t.insert(x);
            break;
        case 2:
            cout << "Enter key to search: ";
            cin >> x;
            if (t.search(x) != NULL)
                cout << x << " is present" << endl;
            else
                cout << x << " is not present" << endl;
            break;
        case 3:
            cout << "Traversal: ";
            t.traverse();
            break;
        case 4:
            break;
        default:
            cout << "Invalid choice" << endl;
        }
    } while (choice != 4);
    return 0;
}
