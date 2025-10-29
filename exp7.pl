#sudo apt-get install swi-prolog (only for ubuntu)

% -------------------------------
% Aim: To study Family Relationships using Prolog
% -------------------------------

% -------- Facts --------
parent(john, mary).
parent(john, bob).
parent(susan, mary).
parent(susan, bob).
parent(mary, alice).
parent(mary, charlie).

% -------- Gender Facts --------
female(mary).
female(susan).
female(alice).
female(charlie).

male(john).
male(bob).

% -------- Rules --------
mother(X, Y) :- parent(X, Y), female(X).
father(X, Y) :- parent(X, Y), male(X).

% -------------------------------
% Sample Queries:
% -------------------------------
% 1. To find out who are the parents of Mary:
% ?- parent(X, mary).

% 2. To find out if John is Mary's father:
% ?- father(john, mary).

% 3. To find out if Susan is Alice's mother:
% ?- mother(susan, alice).

% 4. To find all mothers in the database:
% ?- mother(X, Y).

% 5. To find all fathers in the database:
% ?- father(X, Y).
