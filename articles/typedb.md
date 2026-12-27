---
title: TypeDB
category: Graph databases
summary: TypeDB is an open-source, distributed database management system that relies on a user-defined type system to model, manage, and query data.
tags: graph databases, free database management systems, free software programmed in rust, typedb
---

TypeDB is an open-source, distributed database management system that relies on a user-defined type system to model, manage, and query data.
## Overview
The data model of TypeDB is based on primitives from conceptual data modeling, which are implemented in a type system ( see ) and is intuitively understood as a hypergraph structure. The type system can be extended with user-defined types, type dependencies, and subtyping, which together act as a database schema. The model has been mathematically defined under the name polymorphic entity-relation-attribute model .
To specify schemas and to create, modify, and extract data from the TypeDB database, programmers use the query language TypeQL . The language is noteworthy for its intended resemblance to natural language, following a subject–verb–object statement structure for a fixed set of "key verbs" ( see ).
## History
TypeDB has roots in the knowledge representation system Grakn (a portmanteau of the words "graph" and "knowledge"), which was initially developed at the University of Cambridge Computer Science Department. Grakn was commercialized in 2017 led by then CEO Haikal Pribadi, and development was taken over by Grakn Labs Ltd.
In 2021, the first version of TypeDB was built from Grakn with the intention of creating a general-purpose database. The query language of Grakn, Graql, was incorporated into TypeDB's query language, TypeQL, at the same time.
TypeDB Cloud, the database-as-a-service edition of TypeDB, was first launched at the end of 2023.
In December 2024, TypeDB 3.0 was released, with a full rewrite of the original Java-based database to Rust and significant enhancements in TypeQL.
As of mid 2025, long time CEO Haikal Pribadi stepped down and left the business. He was succeeded by Callum Hemsley who transitioned from COO to interim CEO. Joshua Send, who was an engineering leader at the company and the architect of TypeDB 3.0 stepped up as the company's first dedicated CTO.
## Grakn version history
The initial version of Grakn, version 0.1.1, was released on September 15, 2016.
Grakn 1.0.0 was released on December 14, 2017.
Grakn 2.0.0 was released on April 1, 2021.
## TypeDB version history
TypeDB 2.1.0, the first public version of TypeDB, was released on May 20, 2021.
## Database architecture
General database features include the following.
## Data and query model
TypeDB's data and query model differs from traditional relational database management systems in the following points.
## Limitations
By relying on a non-standard data and query model, TypeDB (at present) has no support for the integration of established relational or column-oriented database standards, file formats (such as CSV, Parquet), or the query language SQL. Moreover, TypeDB has no direct facility for working with unstructured data or vector data.
## Query language
TypeQL, the query language of TypeDB, acts both as data definition and data manipulation language.
The query language builds on well-known ideas from conceptual modeling, referring to independent types holding objects as entity types, dependent types holding objects as relation types, and types holding values as attribute types. The language is composed of query clauses comprising statements . Statements, especially for data manipulation, usually follow a subject–verb–object structure.
The formal specification of the query language was presented at ACM PODS 2024, where it received the "Best Newcomer" Award.
## Examples
The following (incomplete) query creates a type schema using a query clause.
The following query retrieves objects and values from the database that match the pattern given in the clause.
## Licensing
The open-source edition of TypeDB is published under the Mozilla Public License.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=TypeDB&oldid=1388585975
