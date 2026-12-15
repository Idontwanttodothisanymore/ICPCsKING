# B. Hidden Polynomial

**Time limit:** 3 s · **Memory limit:** 256 MB · **Type:** interactive
### Legend

This is an interactive problem.

There is a hidden polynomial of degree $n$:
$$f(x)=a_0+a_1x+a_2x^2+\cdots+a_nx^n$$
with integer coefficients $0 \le a_i < 10^5$. You are given $n$ ($1 \le n \le 10^5$), but the coefficients themselves are hidden.

In one query you may choose an integer $x$ ($0 \le x \le 10^5$), and the interactor will tell you the exact value of $f(x)$. Note that $f(x)$ can be very large: it is printed in full, without any modulo.

Determine all coefficients $a_0,a_1,\dots,a_n$ of every test case, using **at most $10$** queries per test case.

### Input

The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases.

Each test case is described by a single line containing one integer $n$ ($1 \le n \le 10^5$) — the degree of the hidden polynomial of this test case.

It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

### Interaction

The test cases are processed one after another, in the order they are given. For each test case you may do the following:

To ask a query, print
```
? x
```
on a separate line ($0 \le x \le 10^5$) and flush the output. The interactor prints a single integer — the value of $f(x)$ in decimal notation, with no leading zeros.

You may ask at most $10$ queries **for the current test case**.

When you know the answer for the current test case, print
```
! a_0 a_1 ... a_n
```
on a separate line and flush it. The line must contain exactly $n+1$ integers, each between $0$ and $99999$. After that, proceed to the next test case.

If your query is invalid ($x$ out of range), or you ask more than $10$ queries for one test case, the interactor terminates and your solution receives Wrong Answer.

### Example

```
1
? 0
3
? 1
12
? 2
31
! 3 4 5
```

### Note

In the example $t=1$ and $n=2$. The hidden polynomial is $f(x)=3+4x+5x^2$, so the queries return $f(0)=3$, $f(1)=12$ and $f(2)=31$. The answer is $3\ 4\ 5$.

---

# F1. Two Tokens (minimum time)

**Time limit:** 2 s · **Memory limit:** 256 MB · **Checker:** `ncmp`

### Legend

You are given an undirected graph with $n$ vertices and $m$ edges. Two tokens $c_1$ and $c_2$ are placed at vertices $s_1$ and $s_2$ respectively.

Every second you perform **exactly one** of the following actions:

- move $c_1$ along an edge (from its current vertex to an adjacent vertex);
- move $c_2$ along an edge;
- if $c_1$ and $c_2$ are at the endpoints of the same edge (that is, they are adjacent), swap the two tokens.

Both tokens are allowed to occupy the same vertex at any moment. The tokens are distinguishable: $c_1$ must finish at $t_1$ and $c_2$ must finish at $t_2$.

Find the minimum number of seconds needed to move the tokens from $(s_1,s_2)$ to $(t_1,t_2)$.

### Input

The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.

For each test case, the first line contains two integers $n$ and $m$ ($2 \le n \le 2\cdot 10^5$, $0 \le m \le 2\cdot 10^5$).

Each of the next $m$ lines contains two integers $u_i, v_i$ ($1 \le u_i, v_i \le n$, $u_i \ne v_i$) — an edge of the graph. The graph is simple: it has no self-loops and no multiple edges.

The next line contains two integers $s_1, s_2$ ($1 \le s_1,s_2 \le n$) — the initial positions.

The last line of the test case contains two integers $t_1, t_2$ ($1 \le t_1,t_2 \le n$) — the target positions.

The graph is not necessarily connected.

It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$, and the sum of $m$ over all test cases does not exceed $2\cdot 10^5$.

### Output

For each test case, print a single integer — the minimum number of seconds, or $-1$ if it is impossible.

### Example

```
2
3 2
1 2
2 3
1 2
2 1
4 4
1 2
2 3
3 4
4 1
1 3
3 1
```
```
1
3
```

### Note

In the first test case the tokens are already adjacent, so one swap solves the problem in one second.

In the second test case one optimal sequence is: move $c_2$ from $3$ to $2$, swap the tokens, then move $c_1$ from $2$ to $3$.

---

# F2. Two Tokens (count the shortest ways)

**Time limit:** 3 s · **Memory limit:** 256 MB · **Checker:** `wcmp`

### Legend

You are given an undirected graph with $n$ vertices and $m$ edges. Two tokens $c_1$ and $c_2$ are placed at vertices $s_1$ and $s_2$ respectively.

Every second you perform **exactly one** of the following actions:

- move $c_1$ along an edge (from its current vertex to an adjacent vertex);
- move $c_2$ along an edge;
- if $c_1$ and $c_2$ are at the endpoints of the same edge (that is, they are adjacent), swap the two tokens.

Both tokens are allowed to occupy the same vertex at any moment. The tokens are distinguishable: $c_1$ must finish at $t_1$ and $c_2$ must finish at $t_2$.

Let $T$ be the minimum number of seconds needed. Count the number of different sequences of actions of length exactly $T$ that move the tokens from $(s_1,s_2)$ to $(t_1,t_2)$. Two sequences are different if at some second the performed action is different (a different token is moved, a different edge is used, or a swap is performed instead of a move). Print the count modulo $998244353$.

### Input

The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.

For each test case, the first line contains two integers $n$ and $m$ ($2 \le n \le 2\cdot 10^5$, $0 \le m \le 2\cdot 10^5$).

Each of the next $m$ lines contains two integers $u_i, v_i$ ($1 \le u_i, v_i \le n$, $u_i \ne v_i$) — an edge of the graph. The graph is simple: it has no self-loops and no multiple edges.

The next line contains two integers $s_1, s_2$ ($1 \le s_1,s_2 \le n$) — the initial positions.

The last line of the test case contains two integers $t_1, t_2$ ($1 \le t_1,t_2 \le n$) — the target positions.

The graph is not necessarily connected.

It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$, and the sum of $m$ over all test cases does not exceed $2\cdot 10^5$.

### Output

For each test case, print two integers $T$ and $W$ on a single line, where $T$ is the minimum number of seconds and $W$ is the number of shortest sequences of actions modulo $998244353$.

If the tokens cannot be moved to the target positions, print $-1$ for that test case.

### Example

```
3
3 2
1 2
2 3
1 2
2 1
4 4
1 2
2 3
3 4
4 1
1 3
3 1
3 2
1 2
2 3
1 1
3 3
```
```
1 1
3 3
4 6
```

### Note

In the first test case the only shortest sequence is the immediate swap.

In the second test case $T=3$ and the three optimal sequences are:

1. move $c_2$ from $3$ to $2$, swap, move $c_1$ from $2$ to $3$;
2. move $c_2$ from $3$ to $4$, swap, move $c_1$ from $4$ to $3$;
3. move $c_1$ from $1$ to $2$, swap, move $c_2$ from $2$ to $1$.

In the third test case both tokens must walk $1 \to 2 \to 3$, which takes $4$ actions in total, and the two walks can be interleaved in $\binom{4}{2}=6$ ways.
