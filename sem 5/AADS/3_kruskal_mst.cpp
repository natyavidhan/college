#include <iostream>
#include <algorithm>
using namespace std;

struct Edge
{
    int u, v, w;
};

int parent[100], rnk[100];

void makeSet(int n)
{
    for (int i = 0; i < n; i++)
    {
        parent[i] = i;
        rnk[i] = 0;
    }
}

int findSet(int x)
{
    if (parent[x] != x)
        parent[x] = findSet(parent[x]);   // path compression
    return parent[x];
}

void unionSet(int x, int y)
{
    int a = findSet(x);
    int b = findSet(y);
    if (rnk[a] < rnk[b])
        parent[a] = b;
    else if (rnk[a] > rnk[b])
        parent[b] = a;
    else
    {
        parent[b] = a;
        rnk[a]++;
    }
}

bool compare(Edge a, Edge b)
{
    return a.w < b.w;
}

int main()
{
    int n, e;
    Edge edges[100];
    cout << "Enter number of vertices and edges: ";
    cin >> n >> e;
    cout << "Enter edges (u v weight):" << endl;
    for (int i = 0; i < e; i++)
        cin >> edges[i].u >> edges[i].v >> edges[i].w;

    sort(edges, edges + e, compare);
    makeSet(n);

    int total = 0, count = 0;
    cout << "\nEdges in the MST:" << endl;
    for (int i = 0; i < e && count < n - 1; i++)
    {
        if (findSet(edges[i].u) != findSet(edges[i].v))
        {
            cout << edges[i].u << " - " << edges[i].v << " : " << edges[i].w << endl;
            total += edges[i].w;
            unionSet(edges[i].u, edges[i].v);
            count++;
        }
    }
    cout << "Total weight of MST = " << total << endl;
    return 0;
}
