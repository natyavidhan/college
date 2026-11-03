#include <iostream>
#include <string>
using namespace std;

void computeLPS(string pat, int lps[])
{
    int m = pat.length();
    int len = 0;
    lps[0] = 0;
    int i = 1;
    while (i < m)
    {
        if (pat[i] == pat[len])
        {
            len++;
            lps[i] = len;
            i++;
        }
        else
        {
            if (len != 0)
                len = lps[len - 1];
            else
            {
                lps[i] = 0;
                i++;
            }
        }
    }
}

void KMPSearch(string txt, string pat)
{
    int n = txt.length();
    int m = pat.length();
    int lps[100];
    computeLPS(pat, lps);

    cout << "LPS array: ";
    for (int k = 0; k < m; k++)
        cout << lps[k] << " ";
    cout << endl;

    int i = 0, j = 0;
    bool found = false;
    while (i < n)
    {
        if (txt[i] == pat[j])
        {
            i++;
            j++;
        }
        if (j == m)
        {
            cout << "Pattern found at index " << i - j << endl;
            found = true;
            j = lps[j - 1];
        }
        else if (i < n && txt[i] != pat[j])
        {
            if (j != 0)
                j = lps[j - 1];
            else
                i++;
        }
    }
    if (!found)
        cout << "Pattern not found" << endl;
}

int main()
{
    string txt, pat;
    cout << "Enter the text: ";
    getline(cin, txt);
    cout << "Enter the pattern: ";
    getline(cin, pat);
    KMPSearch(txt, pat);
    return 0;
}
