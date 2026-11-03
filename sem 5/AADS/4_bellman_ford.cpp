#include <iostream>
using namespace std;

#define INF 99999

struct Edge
{
    int u, v, w;
};

int main()
{
    int n, e, src;
    Edge edges[100];
    int dist[100];

    cout << "Enter number of vertices and edges: ";
    cin >> n >> e;
    cout << "Enter edges (u v weight):" << endl;
    for (int i = 0; i < e; i++)
        cin >> edges[i].u >> edges[i].v >> edges[i].w;
    cout << "Enter source vertex: ";
    cin >> src;

    for (int i = 0; i < n; i++)
        dist[i] = INF;
    dist[src] = 0;

    // relax all edges n-1 times
    for (int i = 1; i <= n - 1; i++)
    {
        for (int j = 0; j < e; j++)
        {
            int u = edges[j].u, v = edges[j].v, w = edges[j].w;
            if (dist[u] != INF && dist[u] + w < dist[v])
                dist[v] = dist[u] + w;
        }
    }

    // check for negative weight cycle
    for (int j = 0; j < e; j++)
    {
        int u = edges[j].u, v = edges[j].v, w = edges[j].w;
        if (dist[u] != INF && dist[u] + w < dist[v])
        {
            cout << "Graph contains a negative weight cycle" << endl;
            return 0;
        }
    }

    cout << "\nVertex\tDistance from source " << src << endl;
    for (int i = 0; i < n; i++)
    {
        if (dist[i] == INF)
            cout << i << "\tINF" << endl;
        else
            cout << i << "\t" << dist[i] << endl;
    }
    return 0;
}
