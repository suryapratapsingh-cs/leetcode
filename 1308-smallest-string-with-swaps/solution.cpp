class Solution {
    vector<int> parent, rank;

    int find(int i) {
        if (parent[i] == i) return i;
        return parent[i] = find(parent[i]);
    }

    void unite(int i, int j) {
        int rootI = find(i);
        int rootJ = find(j);
        if (rootI != rootJ) {
            if (rank[rootI] < rank[rootJ]) swap(rootI, rootJ);
            parent[rootJ] = rootI;
            if (rank[rootI] == rank[rootJ]) rank[rootI]++;
        }
    }

public:
    string smallestStringWithSwaps(string s, vector<vector<int>>& pairs) {
        int n = s.size();
        parent.resize(n);
        rank.resize(n, 0);
        iota(parent.begin(), parent.end(), 0);

        for (const auto& p : pairs) {
            unite(p[0], p[1]);
        }

        unordered_map<int, vector<int>> components;
        for (int i = 0; i < n; ++i) {
            components[find(i)].push_back(i);
        }

        string ans(n, ' ');
        for (auto& [root, indices] : components) {
            string chars = "";
            for (int idx : indices) {
                chars += s[idx];
            }
            sort(chars.begin(), chars.end());
            for (int i = 0; i < indices.size(); ++i) {
                ans[indices[i]] = chars[i];
            }
        }

        return ans;
    }
};
