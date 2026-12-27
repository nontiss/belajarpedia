---
title: Two ears theorem
category: Theorems about polygons
summary: In geometry, the two ears theorem states that every simple polygon with more than three vertices has at least two ears, vertices that can be removed from the polygon without introducing any crossings.
tags: theorems about polygons, theorem
---

In geometry, the two ears theorem states that every simple polygon with more than three vertices has at least two ears, vertices that can be removed from the polygon without introducing any crossings. The two ears theorem is equivalent to the existence of polygon triangulations. It is frequently attributed to Gary H. Meisters, but was proved earlier by Max Dehn.
## Statement
A simple polygon is a simple closed curve in the Euclidean plane consisting of finitely many line segments in a cyclic sequence, with each two consecutive line segments meeting at a common endpoint, and no other intersections. By the Jordan curve theorem, it separates the plane into two regions, one of which (the interior of the polygon) is bounded.
Triangulation algorithms based on this principle have been called ear-clipping algorithms . Although a naive implementation is slow, ear-clipping can be sped up by the observation that a triple of consecutive vertices of a polygon forms an ear if and only if the central vertex of the triple is convex and the triple forms a triangle that does not contain any reflex vertices. By maintaining a queue of triples with this property, and repeatedly removing an ear from the queue and updating the adjacent triples, it is possible to perform ear-clipping in time , where is the number of input vertices and is the number of reflex vertices.
If a simple polygon is triangulated, then a triple of consecutive vertices forms an ear if is a convex vertex and none of its other neighbors in the triangulation lie in triangle . By testing all neighbors of all vertices, it is possible to find all the ears of a triangulated simple polygon in linear time. Alternatively, it is also possible to find a single ear of a simple polygon in linear time, without triangulating the polygon.
## Related types of vertex
An ear is called exposed when its central vertex is a vertex of the convex hull of the polygon. However, it is possible for a polygon to have no exposed ears.
Ears are a special case of a principal vertex , a vertex such that the line segment connecting the vertex's neighbors does not cross the polygon or touch any other vertex of it. A principal vertex for which this line segment lies outside the polygon is called a mouth . Analogously to the two ears theorem, every non-convex simple polygon has at least one mouth. Polygons with the minimum number of principal vertices of both types, two ears and a mouth, are called anthropomorphic polygons. Repeatedly finding and removing a mouth from a non-convex polygon will eventually turn it into the convex hull of the initial polygon. This principle can be applied to the surrounding polygons of a set of points; these are polygons that use some of the points as vertices, and contain the rest of them. Removing a mouth from a surrounding polygon produces another surrounding polygon, and the family of all surrounding polygons can be found by reversing this mouth-removal process, starting from the convex hull.
## Proof
Let be an arbitrary vertex of the polygon, and let and be the two vertices adjacent with around the polygon. Define to be a convex corner if there is a point on the edge and a point on the edge such that the line lies within the polygon. If the points were the vertices then would be an ear, but in general there may be convex corners that are not ears.
## History and proof
The two ears theorem is often attributed to a 1975 paper by Gary H. Meisters, from which the "ear" terminology originated. However, the theorem was proved earlier by Max Dehn (circa 1899) as part of a proof of the Jordan curve theorem. The proof presented in this article follows Dehn's.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Two_ears_theorem&oldid=1391619382
