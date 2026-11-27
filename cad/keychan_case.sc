{
  "format": "solidcraft/68",
  "name": "Untitled",
  "units": "mm",
  "params": [
    {
      "name": "d1",
      "expr": "6",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d6",
      "expr": "1",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d9",
      "expr": "1.3",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d12",
      "expr": "4",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d16",
      "expr": "1.7",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d19",
      "expr": "1.7",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d35",
      "expr": "6",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d40",
      "expr": "1.3",
      "unit": "mm",
      "model": true
    }
  ],
  "features": [
    {
      "id": 1,
      "name": "Contorno",
      "suppressed": false,
      "type": "sketch",
      "plane": {
        "type": "origin",
        "name": "XY"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [-14.0, -28.0],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-20.0, -22.0],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-14.0, -22.0],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [14.0, -28.0],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [20.0, -22.0],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [14.0, -22.0],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [20.0, 22.0],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [14.0, 28.0],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [14.0, 22.0],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-14.0, 28.0],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-20.0, 22.0],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-14.0, 22.0],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [0.0, 0.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 6.0,
            "param": "d1"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 2,
      "name": "Corpo",
      "suppressed": false,
      "body_names": [
        "Frente"
      ],
      "param_names": [
        "d2"
      ],
      "type": "extrude",
      "sketch": 1,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "21.8",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "new_body"
    },
    {
      "id": 3,
      "name": "Fillet1",
      "suppressed": false,
      "param_names": [
        "d3"
      ],
      "edge_refs": [
        {
          "dir": [1.0, 0.0, 0.0],
          "min": [-20.0, -28.0, 0.0],
          "max": [20.0, 28.0, 21.800000000000008]
        }
      ],
      "edge_names": [
        "F2:side:l1|F2:start"
      ],
      "type": "fillet",
      "edges": [
        [0.0, -28.0, 0.0]
      ],
      "radius": "3",
      "body": "Frente",
      "turn": "auto"
    },
    {
      "id": 4,
      "name": "Fillet2",
      "suppressed": false,
      "param_names": [
        "d4"
      ],
      "edge_refs": [
        {
          "dir": [1.0, 0.0, 0.0],
          "min": [-20.0, -28.0, 0.0],
          "max": [20.0, 28.0, 21.800000000000008]
        }
      ],
      "edge_names": [
        "F2:side:l1|F2:top"
      ],
      "type": "fillet",
      "edges": [
        [0.0, -28.0, 21.8]
      ],
      "radius": "0.4",
      "body": "Frente",
      "turn": "auto"
    },
    {
      "id": 5,
      "name": "Bolso tela",
      "suppressed": false,
      "param_names": [
        "d5"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "1.2"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [-15.05, -19.8],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-16.05, -18.8],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-15.05, -18.8],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [15.05, -19.8],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [16.05, -18.8],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [15.05, -18.8],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [16.05, 18.8],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [15.05, 19.8],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [15.05, 18.8],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-15.05, 19.8],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-16.05, 18.8],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-15.05, 18.8],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [0.0, 0.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 1.0,
            "param": "d6"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 6,
      "name": "Bolso tela",
      "suppressed": false,
      "param_names": [
        "d7"
      ],
      "type": "extrude",
      "sketch": 5,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "6",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 7,
      "name": "Interior",
      "suppressed": false,
      "param_names": [
        "d8"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "7.2"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [-16.099999999999998, -25.7],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-17.4, -24.4],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-16.099999999999998, -24.4],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [16.099999999999998, -25.7],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [17.4, -24.4],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [16.099999999999998, -24.4],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [17.4, 24.4],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [16.099999999999998, 25.7],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [16.099999999999998, 24.4],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-16.099999999999998, 25.7],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-17.4, 24.4],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-16.099999999999998, 24.4],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [0.0, 0.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 1.3,
            "param": "d9"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 8,
      "name": "Interior",
      "suppressed": false,
      "param_names": [
        "d10"
      ],
      "type": "extrude",
      "sketch": 7,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "21.8",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 9,
      "name": "Janela tela",
      "suppressed": false,
      "param_names": [
        "d11"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "0"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [-10.399999999999999, -16.8],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-14.4, -12.8],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-10.4, -12.8],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [10.399999999999999, -16.8],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [14.4, -12.8],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [10.4, -12.8],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [14.4, 12.8],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [10.399999999999999, 16.8],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [10.4, 12.8],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-10.399999999999999, 16.8],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-14.4, 12.8],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-10.4, 12.8],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [0.0, 0.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 4.0,
            "param": "d12"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 10,
      "name": "Janela tela",
      "suppressed": false,
      "param_names": [
        "d13"
      ],
      "type": "extrude",
      "sketch": 9,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "2.2",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 11,
      "name": "Chamfer1",
      "suppressed": false,
      "param_names": [
        "d14"
      ],
      "edge_refs": [
        {
          "dir": [-1.0, 0.0, 0.0],
          "min": [-20.000000000000004, -28.0, 0.0],
          "max": [20.000000000000004, 28.0, 21.80000000000001]
        }
      ],
      "edge_names": [
        "F10:side:l1|F2:start"
      ],
      "type": "chamfer",
      "edges": [
        [0.0, -16.8, 0.0]
      ],
      "distance": "0.8",
      "body": "Frente"
    },
    {
      "id": 12,
      "name": "USB-C carregar (TP4056)",
      "suppressed": false,
      "param_names": [
        "d15"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "-29"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [-3.0, -10.8],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-4.7, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-3.0, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [3.0, -10.8],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [4.7, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [3.0, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [4.7, -8.9],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [3.0, -7.2],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [3.0, -8.9],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-3.0, -7.2],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-4.7, -8.9],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-3.0, -8.9],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [0.0, -9.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 1.7,
            "param": "d16"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 13,
      "name": "USB-C carregar (TP4056)",
      "suppressed": false,
      "param_names": [
        "d17"
      ],
      "type": "extrude",
      "sketch": 12,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "4.300000000000001",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 14,
      "name": "USB-C programar (ESP32)",
      "suppressed": false,
      "param_names": [
        "d18"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "24.7"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [-3.0, -10.8],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-4.7, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-3.0, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [3.0, -10.8],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [4.7, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [3.0, -9.100000000000001],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [4.7, -8.9],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [3.0, -7.2],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [3.0, -8.9],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-3.0, -7.2],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-4.7, -8.9],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-3.0, -8.9],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [0.0, -9.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 1.7,
            "param": "d19"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 15,
      "name": "USB-C programar (ESP32)",
      "suppressed": false,
      "param_names": [
        "d20"
      ],
      "type": "extrude",
      "sketch": 14,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "4.300000000000001",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 16,
      "name": "Canal tampa",
      "suppressed": false,
      "param_names": [
        "d21"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "19.5"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p1",
            "pos": [-11.5, 25.2],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [11.5, 25.2],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [11.5, 26.85],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [-11.5, 26.85],
            "fixed": false
          },
          {
            "id": "p5",
            "pos": [-11.5, -26.85],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [11.5, -26.85],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [11.5, -25.2],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [-11.5, -25.2],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [16.9, -17.5],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [18.55, -17.5],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [18.55, 17.5],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [16.9, 17.5],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [-18.55, -17.5],
            "fixed": false
          },
          {
            "id": "p14",
            "pos": [-16.9, -17.5],
            "fixed": false
          },
          {
            "id": "p15",
            "pos": [-16.9, 17.5],
            "fixed": false
          },
          {
            "id": "p16",
            "pos": [-18.55, 17.5],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 2,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 2,
            "b": 3,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 3,
            "b": 4,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 4,
            "b": 1,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 5,
            "b": 6,
            "construction": false
          },
          {
            "id": "l6",
            "type": "line",
            "a": 6,
            "b": 7,
            "construction": false
          },
          {
            "id": "l7",
            "type": "line",
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "l8",
            "type": "line",
            "a": 8,
            "b": 5,
            "construction": false
          },
          {
            "id": "l9",
            "type": "line",
            "a": 9,
            "b": 10,
            "construction": false
          },
          {
            "id": "l10",
            "type": "line",
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l11",
            "type": "line",
            "a": 11,
            "b": 12,
            "construction": false
          },
          {
            "id": "l12",
            "type": "line",
            "a": 12,
            "b": 9,
            "construction": false
          },
          {
            "id": "l13",
            "type": "line",
            "a": 13,
            "b": 14,
            "construction": false
          },
          {
            "id": "l14",
            "type": "line",
            "a": 14,
            "b": 15,
            "construction": false
          },
          {
            "id": "l15",
            "type": "line",
            "a": 15,
            "b": 16,
            "construction": false
          },
          {
            "id": "l16",
            "type": "line",
            "a": 16,
            "b": 13,
            "construction": false
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "horizontal",
            "l": 4
          },
          {
            "id": "k6",
            "type": "horizontal",
            "l": 6
          },
          {
            "id": "k7",
            "type": "vertical",
            "l": 5
          },
          {
            "id": "k8",
            "type": "vertical",
            "l": 7
          },
          {
            "id": "k9",
            "type": "horizontal",
            "l": 8
          },
          {
            "id": "k10",
            "type": "horizontal",
            "l": 10
          },
          {
            "id": "k11",
            "type": "vertical",
            "l": 9
          },
          {
            "id": "k12",
            "type": "vertical",
            "l": 11
          },
          {
            "id": "k13",
            "type": "horizontal",
            "l": 12
          },
          {
            "id": "k14",
            "type": "horizontal",
            "l": 14
          },
          {
            "id": "k15",
            "type": "vertical",
            "l": 13
          },
          {
            "id": "k16",
            "type": "vertical",
            "l": 15
          }
        ],
        "counters": {
          "k": 16,
          "l": 16,
          "p": 16
        }
      }
    },
    {
      "id": 17,
      "name": "Canal tampa",
      "suppressed": false,
      "param_names": [
        "d22"
      ],
      "type": "extrude",
      "sketch": 16,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "3.3",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 18,
      "name": "Ranhura trava",
      "suppressed": false,
      "param_names": [
        "d23"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "20.2"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p1",
            "pos": [-9.5, 25.7],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [9.5, 25.7],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [9.5, 27.25],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [-9.5, 27.25],
            "fixed": false
          },
          {
            "id": "p5",
            "pos": [-9.5, -27.25],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [9.5, -27.25],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [9.5, -25.7],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [-9.5, -25.7],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 2,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 2,
            "b": 3,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 3,
            "b": 4,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 4,
            "b": 1,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 5,
            "b": 6,
            "construction": false
          },
          {
            "id": "l6",
            "type": "line",
            "a": 6,
            "b": 7,
            "construction": false
          },
          {
            "id": "l7",
            "type": "line",
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "l8",
            "type": "line",
            "a": 8,
            "b": 5,
            "construction": false
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "horizontal",
            "l": 4
          },
          {
            "id": "k6",
            "type": "horizontal",
            "l": 6
          },
          {
            "id": "k7",
            "type": "vertical",
            "l": 5
          },
          {
            "id": "k8",
            "type": "vertical",
            "l": 7
          }
        ],
        "counters": {
          "k": 8,
          "l": 8,
          "p": 8
        }
      }
    },
    {
      "id": 19,
      "name": "Ranhura trava",
      "suppressed": false,
      "param_names": [
        "d24"
      ],
      "type": "extrude",
      "sketch": 18,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "1.2",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 20,
      "name": "Entalhe abrir",
      "suppressed": false,
      "param_names": [
        "d25"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "YZ"
        },
        "distance": "-21"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p1",
            "pos": [-6.0, 20.6],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [6.0, 20.6],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [6.0, 22.8],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [-6.0, 22.8],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 2,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 2,
            "b": 3,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 3,
            "b": 4,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 4,
            "b": 1,
            "construction": false
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          }
        ],
        "counters": {
          "k": 4,
          "l": 4,
          "p": 4
        }
      }
    },
    {
      "id": 21,
      "name": "Entalhe abrir",
      "suppressed": false,
      "param_names": [
        "d26"
      ],
      "type": "extrude",
      "sketch": 20,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "2.2",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 22,
      "name": "Colunas placa",
      "suppressed": false,
      "param_names": [
        "d27"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "1.2"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p1",
            "pos": [14.9, 23.2],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [17.9, 23.2],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [17.9, 26.2],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [14.9, 26.2],
            "fixed": false
          },
          {
            "id": "p5",
            "pos": [14.9, -26.2],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [17.9, -26.2],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [17.9, -23.2],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [14.9, -23.2],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [-17.9, -26.2],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [-14.9, -26.2],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-14.9, -23.2],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-17.9, -23.2],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 2,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 2,
            "b": 3,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 3,
            "b": 4,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 4,
            "b": 1,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 5,
            "b": 6,
            "construction": false
          },
          {
            "id": "l6",
            "type": "line",
            "a": 6,
            "b": 7,
            "construction": false
          },
          {
            "id": "l7",
            "type": "line",
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "l8",
            "type": "line",
            "a": 8,
            "b": 5,
            "construction": false
          },
          {
            "id": "l9",
            "type": "line",
            "a": 9,
            "b": 10,
            "construction": false
          },
          {
            "id": "l10",
            "type": "line",
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l11",
            "type": "line",
            "a": 11,
            "b": 12,
            "construction": false
          },
          {
            "id": "l12",
            "type": "line",
            "a": 12,
            "b": 9,
            "construction": false
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "horizontal",
            "l": 4
          },
          {
            "id": "k6",
            "type": "horizontal",
            "l": 6
          },
          {
            "id": "k7",
            "type": "vertical",
            "l": 5
          },
          {
            "id": "k8",
            "type": "vertical",
            "l": 7
          },
          {
            "id": "k9",
            "type": "horizontal",
            "l": 8
          },
          {
            "id": "k10",
            "type": "horizontal",
            "l": 10
          },
          {
            "id": "k11",
            "type": "vertical",
            "l": 9
          },
          {
            "id": "k12",
            "type": "vertical",
            "l": 11
          }
        ],
        "counters": {
          "k": 12,
          "l": 12,
          "p": 12
        }
      }
    },
    {
      "id": 23,
      "name": "Colunas placa",
      "suppressed": false,
      "param_names": [
        "d28"
      ],
      "type": "extrude",
      "sketch": 22,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "10.700000000000003",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 24,
      "name": "Alca base",
      "suppressed": false,
      "param_names": [
        "d29"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "0"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p1",
            "pos": [-3.6, 23.0],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [3.6, 23.0],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [3.6, 30.6],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [-3.6, 30.6],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 2,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 2,
            "b": 3,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 3,
            "b": 4,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 4,
            "b": 1,
            "construction": false
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          }
        ],
        "counters": {
          "k": 4,
          "l": 4,
          "p": 4
        }
      }
    },
    {
      "id": 25,
      "name": "Alca base",
      "suppressed": false,
      "param_names": [
        "d30"
      ],
      "type": "extrude",
      "sketch": 24,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "4",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 26,
      "name": "Alca aro",
      "suppressed": false,
      "param_names": [
        "d31"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "0"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "c1.center",
            "pos": [0.0, 30.6],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "c1",
            "type": "circle",
            "c": 1,
            "r": 3.6,
            "construction": false
          }
        ],
        "constraints": [],
        "counters": {
          "c": 1
        }
      }
    },
    {
      "id": 27,
      "name": "Alca aro",
      "suppressed": false,
      "param_names": [
        "d32"
      ],
      "type": "extrude",
      "sketch": 26,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "4",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 28,
      "name": "Alca furo",
      "suppressed": false,
      "param_names": [
        "d33"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "0"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "c1.center",
            "pos": [0.0, 30.900000000000002],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "c1",
            "type": "circle",
            "c": 1,
            "r": 1.7,
            "construction": false
          }
        ],
        "constraints": [],
        "counters": {
          "c": 1
        }
      }
    },
    {
      "id": 29,
      "name": "Alca furo",
      "suppressed": false,
      "param_names": [
        "d34"
      ],
      "type": "extrude",
      "sketch": 28,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "5",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 30,
      "name": "Tampa",
      "suppressed": false,
      "type": "sketch",
      "plane": {
        "type": "origin",
        "name": "XY"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [36.0, -28.0],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [30.0, -22.0],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [36.0, -22.0],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [64.0, -28.0],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [70.0, -22.0],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [64.0, -22.0],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [70.0, 22.0],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [64.0, 28.0],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [64.0, 22.0],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [36.0, 28.0],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [30.0, 22.0],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [36.0, 22.0],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [50.0, 0.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 6.0,
            "param": "d35"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 31,
      "name": "Tampa",
      "suppressed": false,
      "body_names": [
        "Tampa"
      ],
      "param_names": [
        "d36"
      ],
      "type": "extrude",
      "sketch": 30,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "4.5",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "new_body"
    },
    {
      "id": 32,
      "name": "Fillet3",
      "suppressed": false,
      "param_names": [
        "d37"
      ],
      "edge_refs": [
        {
          "dir": [1.0, 0.0, 0.0],
          "min": [30.0, -28.0, 0.0],
          "max": [70.0, 28.0, 4.5]
        }
      ],
      "edge_names": [
        "F31:side:l1|F31:start"
      ],
      "type": "fillet",
      "edges": [
        [50.0, -28.0, 0.0]
      ],
      "radius": "2",
      "body": "Tampa",
      "turn": "auto"
    },
    {
      "id": 33,
      "name": "Fillet4",
      "suppressed": false,
      "param_names": [
        "d38"
      ],
      "edge_refs": [
        {
          "dir": [1.0, 0.0, 0.0],
          "min": [30.0, -28.0, 0.0],
          "max": [70.0, 28.0, 4.5]
        }
      ],
      "edge_names": [
        "F31:side:l1|F31:top"
      ],
      "type": "fillet",
      "edges": [
        [50.0, -28.0, 4.5]
      ],
      "radius": "0.4",
      "body": "Tampa",
      "turn": "auto"
    },
    {
      "id": 34,
      "name": "Interior tampa",
      "suppressed": false,
      "param_names": [
        "d39"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "1.2"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p5",
            "pos": [33.9, -25.7],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [32.6, -24.4],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [33.9, -24.4],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [66.10000000000001, -25.7],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [67.4, -24.4],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [66.10000000000001, -24.4],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [67.4, 24.4],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [66.10000000000001, 25.7],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [66.10000000000001, 24.4],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [33.9, 25.7],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [32.6, 24.4],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [33.9, 24.4],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [50.0, 0.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 4,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 5,
            "b": 7,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 8,
            "b": 10,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 11,
            "b": 2,
            "construction": false
          },
          {
            "id": "a1",
            "type": "arc",
            "c": 3,
            "a": 2,
            "b": 1,
            "construction": false
          },
          {
            "id": "a2",
            "type": "arc",
            "c": 6,
            "a": 4,
            "b": 5,
            "construction": false
          },
          {
            "id": "a3",
            "type": "arc",
            "c": 9,
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "a4",
            "type": "arc",
            "c": 12,
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 3,
            "b": 9,
            "construction": true
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "tangent",
            "a": 0,
            "b": 4
          },
          {
            "id": "k6",
            "type": "tangent",
            "a": 3,
            "b": 4
          },
          {
            "id": "k7",
            "type": "radius",
            "c": 4,
            "value": 1.3,
            "param": "d40"
          },
          {
            "id": "k8",
            "type": "tangent",
            "a": 0,
            "b": 5
          },
          {
            "id": "k9",
            "type": "tangent",
            "a": 1,
            "b": 5
          },
          {
            "id": "k10",
            "type": "equal",
            "a": 4,
            "b": 5
          },
          {
            "id": "k11",
            "type": "tangent",
            "a": 1,
            "b": 6
          },
          {
            "id": "k12",
            "type": "tangent",
            "a": 2,
            "b": 6
          },
          {
            "id": "k13",
            "type": "equal",
            "a": 4,
            "b": 6
          },
          {
            "id": "k14",
            "type": "tangent",
            "a": 2,
            "b": 7
          },
          {
            "id": "k15",
            "type": "tangent",
            "a": 3,
            "b": 7
          },
          {
            "id": "k16",
            "type": "equal",
            "a": 4,
            "b": 7
          },
          {
            "id": "k17",
            "type": "midpoint",
            "p": 13,
            "l": 8
          }
        ],
        "counters": {
          "a": 4,
          "k": 17,
          "l": 5,
          "p": 13
        }
      }
    },
    {
      "id": 35,
      "name": "Interior tampa",
      "suppressed": false,
      "param_names": [
        "d41"
      ],
      "type": "extrude",
      "sketch": 34,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "4.5",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Tampa"
      ]
    },
    {
      "id": 36,
      "name": "Lingua",
      "suppressed": false,
      "param_names": [
        "d42"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "4.49"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p1",
            "pos": [39.0, 25.7],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [61.0, 25.7],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [61.0, 26.7],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [39.0, 26.7],
            "fixed": false
          },
          {
            "id": "p5",
            "pos": [39.0, -26.7],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [61.0, -26.7],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [61.0, -25.7],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [39.0, -25.7],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [67.4, -17.0],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [68.4, -17.0],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [68.4, 17.0],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [67.4, 17.0],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [31.6, -17.0],
            "fixed": false
          },
          {
            "id": "p14",
            "pos": [32.6, -17.0],
            "fixed": false
          },
          {
            "id": "p15",
            "pos": [32.6, 17.0],
            "fixed": false
          },
          {
            "id": "p16",
            "pos": [31.6, 17.0],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 2,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 2,
            "b": 3,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 3,
            "b": 4,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 4,
            "b": 1,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 5,
            "b": 6,
            "construction": false
          },
          {
            "id": "l6",
            "type": "line",
            "a": 6,
            "b": 7,
            "construction": false
          },
          {
            "id": "l7",
            "type": "line",
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "l8",
            "type": "line",
            "a": 8,
            "b": 5,
            "construction": false
          },
          {
            "id": "l9",
            "type": "line",
            "a": 9,
            "b": 10,
            "construction": false
          },
          {
            "id": "l10",
            "type": "line",
            "a": 10,
            "b": 11,
            "construction": false
          },
          {
            "id": "l11",
            "type": "line",
            "a": 11,
            "b": 12,
            "construction": false
          },
          {
            "id": "l12",
            "type": "line",
            "a": 12,
            "b": 9,
            "construction": false
          },
          {
            "id": "l13",
            "type": "line",
            "a": 13,
            "b": 14,
            "construction": false
          },
          {
            "id": "l14",
            "type": "line",
            "a": 14,
            "b": 15,
            "construction": false
          },
          {
            "id": "l15",
            "type": "line",
            "a": 15,
            "b": 16,
            "construction": false
          },
          {
            "id": "l16",
            "type": "line",
            "a": 16,
            "b": 13,
            "construction": false
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "horizontal",
            "l": 4
          },
          {
            "id": "k6",
            "type": "horizontal",
            "l": 6
          },
          {
            "id": "k7",
            "type": "vertical",
            "l": 5
          },
          {
            "id": "k8",
            "type": "vertical",
            "l": 7
          },
          {
            "id": "k9",
            "type": "horizontal",
            "l": 8
          },
          {
            "id": "k10",
            "type": "horizontal",
            "l": 10
          },
          {
            "id": "k11",
            "type": "vertical",
            "l": 9
          },
          {
            "id": "k12",
            "type": "vertical",
            "l": 11
          },
          {
            "id": "k13",
            "type": "horizontal",
            "l": 12
          },
          {
            "id": "k14",
            "type": "horizontal",
            "l": 14
          },
          {
            "id": "k15",
            "type": "vertical",
            "l": 13
          },
          {
            "id": "k16",
            "type": "vertical",
            "l": 15
          }
        ],
        "counters": {
          "k": 16,
          "l": 16,
          "p": 16
        }
      }
    },
    {
      "id": 37,
      "name": "Lingua",
      "suppressed": false,
      "param_names": [
        "d43"
      ],
      "type": "extrude",
      "sketch": 36,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "2.01",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Tampa"
      ]
    },
    {
      "id": 38,
      "name": "Friso trava",
      "suppressed": false,
      "param_names": [
        "d44"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XY"
        },
        "distance": "5.1"
      },
      "sketch": {
        "points": [
          {
            "id": "origin",
            "pos": [0.0, 0.0],
            "fixed": true
          },
          {
            "id": "p1",
            "pos": [41.0, 26.69],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [59.0, 26.69],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [59.0, 27.0],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [41.0, 27.0],
            "fixed": false
          },
          {
            "id": "p5",
            "pos": [41.0, -27.0],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [59.0, -27.0],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [59.0, -26.69],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [41.0, -26.69],
            "fixed": false
          }
        ],
        "curves": [
          {
            "id": "l1",
            "type": "line",
            "a": 1,
            "b": 2,
            "construction": false
          },
          {
            "id": "l2",
            "type": "line",
            "a": 2,
            "b": 3,
            "construction": false
          },
          {
            "id": "l3",
            "type": "line",
            "a": 3,
            "b": 4,
            "construction": false
          },
          {
            "id": "l4",
            "type": "line",
            "a": 4,
            "b": 1,
            "construction": false
          },
          {
            "id": "l5",
            "type": "line",
            "a": 5,
            "b": 6,
            "construction": false
          },
          {
            "id": "l6",
            "type": "line",
            "a": 6,
            "b": 7,
            "construction": false
          },
          {
            "id": "l7",
            "type": "line",
            "a": 7,
            "b": 8,
            "construction": false
          },
          {
            "id": "l8",
            "type": "line",
            "a": 8,
            "b": 5,
            "construction": false
          }
        ],
        "constraints": [
          {
            "id": "k1",
            "type": "horizontal",
            "l": 0
          },
          {
            "id": "k2",
            "type": "horizontal",
            "l": 2
          },
          {
            "id": "k3",
            "type": "vertical",
            "l": 1
          },
          {
            "id": "k4",
            "type": "vertical",
            "l": 3
          },
          {
            "id": "k5",
            "type": "horizontal",
            "l": 4
          },
          {
            "id": "k6",
            "type": "horizontal",
            "l": 6
          },
          {
            "id": "k7",
            "type": "vertical",
            "l": 5
          },
          {
            "id": "k8",
            "type": "vertical",
            "l": 7
          }
        ],
        "counters": {
          "k": 8,
          "l": 8,
          "p": 8
        }
      }
    },
    {
      "id": 39,
      "name": "Friso trava",
      "suppressed": false,
      "param_names": [
        "d45"
      ],
      "type": "extrude",
      "sketch": 38,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "0.8",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Tampa"
      ]
    }
  ],
  "next_id": 40,
  "next_component_color_index": 0
}