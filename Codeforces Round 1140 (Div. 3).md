A - D 不讲。
##### [E. Division Path](https://codeforces.com/contest/2295/problem/E)

给出 ${}n{}$ 个形如 ${}2^x 3^y{}$ 的数，如果一个数是另一个数的约数，那么在这两个数之间连一条边，求组成的图中最长简单路径的长度。

考虑一些简单路径，一定是不断乘一个数变大的过程。所以可以考虑从路径的末端往前来 dp，由于值域很小，直接开一个二维数组从右下开始更新就可以了。
#####  [F. Monkey Jumps](https://codeforces.com/contest/2295/problem/F)


##### [G. Shortest Statement Ever](https://codeforces.com/contest/2295/problem/G)

给定 ${}n{}$，求：
$$
\left [\sum_{x=1}^n\sum_{y=1}^n\sum_{z=1}^n \gcd(x+y,y+z,x+z)\right] \mod 10^9+7
$$
正难则反，考虑给定 ${}d=\gcd(x+y,y+z,x+z){}$，求满足要求的 ${}x,y,z{}$ 的对数。

得到：$\begin{cases} x+y\equiv 0 \pmod d\\y+z\equiv 0 \pmod d\\x+z\equiv 0 \pmod d\end{cases}$，处理一下，记 ${}r=x+y+z{}$，那么：$\begin{cases}x\equiv  y\equiv z\equiv r\pmod d\\2r \equiv 0\pmod d \end{cases}$.

记 ${}C(d){}$ 为 ${}\gcd{}$ 为 ${}d{}$ 的倍数时 ${}x,y,z{}$ 的对数。根据上面的观察 ${}C(d){}$ 可以简单的写出来。如果 ${}r{}$ 为奇数，那么任意的选取 ${}d{}$ 的倍数就好。否则加上 ${}\frac{d}{2}+kd{}$ 中的选择。

如果只是把所有的 ${}C(d){}\times d$ 加起来，那么是会有重复的，如何去除掉这部分重复的贡献？这就是比较难想的一部分。首先要注意到欧拉函数的这个性质：$$
\sum_{d\mid n}\varphi(d)=n$$
> [!note] 证明
> 
有一个非常巧妙的证明，为了方便理解，先取 ${}n=12{}$，写下这样 ${}12{}$ 个分数：
> $$
\frac{1}{12}, \frac{2}{12}, \frac{3}{12},\frac{4}{12}, \frac{5}{12}, \frac{6}{12},\frac{7}{12}, \frac{8}{12}, \frac{9}{12},\frac{10}{12}, \frac{11}{12}, \frac{12}{12}$$
> 将其约分，得到分母分子互质的 ${}12{}$ 个数，如下：
> $${}\frac{1}{12}, \frac{1}{6}, \frac{1}{4}, \frac{5}{12}, \frac{1}{2}, \frac{7}{12}, \frac{2}{3}, \frac{3}{4}, \frac{5}{6}, \frac{11}{12}, 1{}$$
> 这里的分母都是 ${}n=12{}$ 的约数，分子都是与分母互质的数，因此就证明了上面的式子。

想想我们需要什么，对于 ${}d=12{}$，此时 ${}C(1),C(2),C(3),C(4), C(6),C(12){}$ 都会贡献答案。尝试将贡献答案的式子从 ${}dC(d){}$ 修改为 $w(d)C(d){}{}$，使得：
$$
\sum_{d|n}C(d)w(d)=nC(d)
$$
这样发现取 ${}w(d){}=\varphi(d)$ 就满足要求了，这样最终答案的表达式就是：$$
\sum_{k=1}^{2n} C(k)\varphi(k)$$回顾这道题，可以积累的是欧拉函数的相关性质，正难则反的计数思路。至于 $C(d)$ 的设置（设为 $d$ 的倍数而不是 $d$ 本身）和最后欧拉函数的优化，就是需要灵感的部分了。
