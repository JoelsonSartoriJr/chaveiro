{
  "format": "solidcraft/68",
  "name": "Untitled",
  "units": "mm",
  "params": [
    {
      "name": "d1",
      "expr": "4.2",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d4",
      "expr": "1.3",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d9",
      "expr": "4",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d13",
      "expr": "1.5",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d14",
      "expr": "1",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d17",
      "expr": "1.7",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d20",
      "expr": "1.7",
      "unit": "mm",
      "model": true
    },
    {
      "name": "d40",
      "expr": "4.2",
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
            "pos": [-14.4, -26.9],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-18.6, -22.699999999999996],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-14.400000000000002, -22.7],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [14.4, -26.9],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [18.6, -22.699999999999996],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [14.400000000000002, -22.7],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [18.6, 22.699999999999996],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [14.4, 26.9],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [14.400000000000002, 22.7],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-14.4, 26.9],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-18.6, 22.699999999999996],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-14.400000000000002, 22.7],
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
            "value": 4.2,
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
        "distance": "25.1",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "new_body"
    },
    {
      "id": 3,
      "name": "Interior",
      "suppressed": false,
      "param_names": [
        "d3"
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
            "param": "d4"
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
      "id": 4,
      "name": "Interior",
      "suppressed": false,
      "param_names": [
        "d5"
      ],
      "type": "extrude",
      "sketch": 3,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "25.1",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 5,
      "name": "Fillet1",
      "suppressed": false,
      "param_names": [
        "d6"
      ],
      "edge_refs": [
        {
          "dir": [1.0, 0.0, 0.0],
          "min": [-18.6, -26.9, 0.0],
          "max": [18.6, 26.9, 25.100000000000005]
        }
      ],
      "edge_names": [
        "F2:side:l1|F2:start"
      ],
      "type": "fillet",
      "edges": [
        [0.0, -26.9, 0.0]
      ],
      "radius": "1.5",
      "body": "Frente",
      "turn": "auto"
    },
    {
      "id": 6,
      "name": "Fillet2",
      "suppressed": false,
      "param_names": [
        "d7"
      ],
      "edge_refs": [
        {
          "dir": [1.0, 0.0, 0.0],
          "min": [-18.6, -26.9, -2.2204460492503186e-15],
          "max": [18.6, 26.9, 25.100000000000005]
        }
      ],
      "edge_names": [
        "F2:side:l1|F2:top"
      ],
      "type": "fillet",
      "edges": [
        [0.0, -26.9, 25.1]
      ],
      "radius": "0.4",
      "body": "Frente",
      "turn": "auto"
    },
    {
      "id": 7,
      "name": "Janela tela",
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
      "name": "Janela tela",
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
      "id": 9,
      "name": "Chamfer1",
      "suppressed": false,
      "param_names": [
        "d11"
      ],
      "edge_refs": [
        {
          "dir": [-1.0, 0.0, 0.0],
          "min": [-18.60000000000001, -26.900000000000002, -2.2204460492503186e-15],
          "max": [18.6, 26.9, 25.100000000000005]
        }
      ],
      "edge_names": [
        "F2:start|F8:side:l1"
      ],
      "type": "chamfer",
      "edges": [
        [0.0, -16.8, 0.0]
      ],
      "distance": "0.5",
      "body": "Frente"
    },
    {
      "id": 10,
      "name": "Moldura tela",
      "suppressed": false,
      "param_names": [
        "d12"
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
            "pos": [-15.350000000000001, -20.6],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [-16.85, -19.1],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [-15.350000000000001, -19.1],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [15.350000000000001, -20.6],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [16.85, -19.1],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [15.350000000000001, -19.1],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [16.85, 19.1],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [15.350000000000001, 20.6],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [15.350000000000001, 19.1],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [-15.350000000000001, 20.6],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [-16.85, 19.1],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [-15.350000000000001, 19.1],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [0.0, 0.0],
            "fixed": false
          },
          {
            "id": "p18",
            "pos": [-15.05, -19.8],
            "fixed": false
          },
          {
            "id": "p19",
            "pos": [-16.05, -18.8],
            "fixed": false
          },
          {
            "id": "a5.center",
            "pos": [-15.05, -18.8],
            "fixed": false
          },
          {
            "id": "p20",
            "pos": [15.05, -19.8],
            "fixed": false
          },
          {
            "id": "p21",
            "pos": [16.05, -18.8],
            "fixed": false
          },
          {
            "id": "a6.center",
            "pos": [15.05, -18.8],
            "fixed": false
          },
          {
            "id": "p22",
            "pos": [16.05, 18.8],
            "fixed": false
          },
          {
            "id": "p23",
            "pos": [15.05, 19.8],
            "fixed": false
          },
          {
            "id": "a7.center",
            "pos": [15.05, 18.8],
            "fixed": false
          },
          {
            "id": "p24",
            "pos": [-15.05, 19.8],
            "fixed": false
          },
          {
            "id": "p25",
            "pos": [-16.05, 18.8],
            "fixed": false
          },
          {
            "id": "a8.center",
            "pos": [-15.05, 18.8],
            "fixed": false
          },
          {
            "id": "p26",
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
          },
          {
            "id": "l6",
            "type": "line",
            "a": 14,
            "b": 17,
            "construction": false
          },
          {
            "id": "l7",
            "type": "line",
            "a": 18,
            "b": 20,
            "construction": false
          },
          {
            "id": "l8",
            "type": "line",
            "a": 21,
            "b": 23,
            "construction": false
          },
          {
            "id": "l9",
            "type": "line",
            "a": 24,
            "b": 15,
            "construction": false
          },
          {
            "id": "a5",
            "type": "arc",
            "c": 16,
            "a": 15,
            "b": 14,
            "construction": false
          },
          {
            "id": "a6",
            "type": "arc",
            "c": 19,
            "a": 17,
            "b": 18,
            "construction": false
          },
          {
            "id": "a7",
            "type": "arc",
            "c": 22,
            "a": 20,
            "b": 21,
            "construction": false
          },
          {
            "id": "a8",
            "type": "arc",
            "c": 25,
            "a": 23,
            "b": 24,
            "construction": false
          },
          {
            "id": "l10",
            "type": "line",
            "a": 16,
            "b": 22,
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
            "value": 1.5,
            "param": "d13"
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
          },
          {
            "id": "k18",
            "type": "horizontal",
            "l": 9
          },
          {
            "id": "k19",
            "type": "horizontal",
            "l": 11
          },
          {
            "id": "k20",
            "type": "vertical",
            "l": 10
          },
          {
            "id": "k21",
            "type": "vertical",
            "l": 12
          },
          {
            "id": "k22",
            "type": "tangent",
            "a": 9,
            "b": 13
          },
          {
            "id": "k23",
            "type": "tangent",
            "a": 12,
            "b": 13
          },
          {
            "id": "k24",
            "type": "radius",
            "c": 13,
            "value": 1.0,
            "param": "d14"
          },
          {
            "id": "k25",
            "type": "tangent",
            "a": 9,
            "b": 14
          },
          {
            "id": "k26",
            "type": "tangent",
            "a": 10,
            "b": 14
          },
          {
            "id": "k27",
            "type": "equal",
            "a": 13,
            "b": 14
          },
          {
            "id": "k28",
            "type": "tangent",
            "a": 10,
            "b": 15
          },
          {
            "id": "k29",
            "type": "tangent",
            "a": 11,
            "b": 15
          },
          {
            "id": "k30",
            "type": "equal",
            "a": 13,
            "b": 15
          },
          {
            "id": "k31",
            "type": "tangent",
            "a": 11,
            "b": 16
          },
          {
            "id": "k32",
            "type": "tangent",
            "a": 12,
            "b": 16
          },
          {
            "id": "k33",
            "type": "equal",
            "a": 13,
            "b": 16
          },
          {
            "id": "k34",
            "type": "midpoint",
            "p": 26,
            "l": 17
          }
        ],
        "counters": {
          "a": 8,
          "k": 34,
          "l": 10,
          "p": 26
        }
      }
    },
    {
      "id": 11,
      "name": "Moldura tela",
      "suppressed": false,
      "param_names": [
        "d15"
      ],
      "type": "extrude",
      "sketch": 10,
      "profiles": {
        "type": "curves",
        "loops": [
          [
            "l1",
            "a2",
            "l2",
            "a3",
            "l3",
            "a4",
            "l4",
            "a1"
          ]
        ]
      },
      "extent": {
        "distance": "3",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 12,
      "name": "USB-C carregar (TP4056)",
      "suppressed": false,
      "param_names": [
        "d16"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "-27.9"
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
            "param": "d17"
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
        "d18"
      ],
      "type": "extrude",
      "sketch": 12,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "3",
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
        "d19"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "24.9"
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
            "param": "d20"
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
        "d21"
      ],
      "type": "extrude",
      "sketch": 14,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "3",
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
      "name": "Lingueta botao",
      "suppressed": false,
      "param_names": [
        "d22"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "YZ"
        },
        "distance": "16.4"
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
            "pos": [4.4, 6.3],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [5.0, 6.3],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [5.0, 14.9],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [4.4, 14.9],
            "fixed": false
          },
          {
            "id": "p5",
            "pos": [11.0, 6.3],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [11.6, 6.3],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [11.6, 14.9],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [11.0, 14.9],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [5.0, 6.3],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [11.0, 6.3],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [11.0, 6.9],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [5.0, 6.9],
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
          },
          {
            "id": "k13",
            "type": "coincident",
            "p": 2,
            "q": 9
          },
          {
            "id": "k14",
            "type": "coincident",
            "p": 5,
            "q": 10
          }
        ],
        "counters": {
          "k": 14,
          "l": 12,
          "p": 12
        }
      }
    },
    {
      "id": 17,
      "name": "Lingueta botao",
      "suppressed": false,
      "param_names": [
        "d23"
      ],
      "type": "extrude",
      "sketch": 16,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "4",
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
      "name": "Pino lingueta",
      "suppressed": false,
      "param_names": [
        "d24"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "YZ"
        },
        "distance": "16.799999999999997"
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
            "pos": [7.0, 9.4],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [9.0, 9.4],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [9.0, 11.4],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [7.0, 11.4],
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
      "id": 19,
      "name": "Pino lingueta",
      "suppressed": false,
      "param_names": [
        "d25"
      ],
      "type": "extrude",
      "sketch": 18,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "0.75",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 20,
      "name": "Ranhura baixo",
      "suppressed": false,
      "param_names": [
        "d26"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "-26.3"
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
            "pos": [-10.0, -24.55],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [10.0, -24.55],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [10.0, -23.15],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [-10.0, -23.15],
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
      "name": "Ranhura baixo",
      "suppressed": false,
      "param_names": [
        "d27"
      ],
      "type": "extrude",
      "sketch": 20,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "0.6",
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
      "name": "Ranhura cima",
      "suppressed": false,
      "param_names": [
        "d28"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "25.7"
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
            "pos": [-10.0, -24.55],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [10.0, -24.55],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [10.0, -23.15],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [-10.0, -23.15],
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
      "id": 23,
      "name": "Ranhura cima",
      "suppressed": false,
      "param_names": [
        "d29"
      ],
      "type": "extrude",
      "sketch": 22,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "0.6",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 24,
      "name": "Entalhe abrir",
      "suppressed": false,
      "param_names": [
        "d30"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "YZ"
        },
        "distance": "-19.599999999999998"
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
            "pos": [-6.0, 23.8],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [6.0, 23.8],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [6.0, 26.1],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [-6.0, 26.1],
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
      "name": "Entalhe abrir",
      "suppressed": false,
      "param_names": [
        "d31"
      ],
      "type": "extrude",
      "sketch": 24,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "3",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "cut",
      "targets": [
        "Frente"
      ]
    },
    {
      "id": 26,
      "name": "Colunas placa",
      "suppressed": false,
      "param_names": [
        "d32"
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
      "id": 27,
      "name": "Colunas placa",
      "suppressed": false,
      "param_names": [
        "d33"
      ],
      "type": "extrude",
      "sketch": 26,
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
      "id": 28,
      "name": "Alca base",
      "suppressed": false,
      "param_names": [
        "d34"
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
            "pos": [8.4, 25.9],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [15.6, 25.9],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [15.6, 29.7],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [8.4, 29.7],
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
      "id": 29,
      "name": "Alca base",
      "suppressed": false,
      "param_names": [
        "d35"
      ],
      "type": "extrude",
      "sketch": 28,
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
      "id": 30,
      "name": "Alca aro",
      "suppressed": false,
      "param_names": [
        "d36"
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
            "pos": [12.0, 29.7],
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
      "id": 31,
      "name": "Alca aro",
      "suppressed": false,
      "param_names": [
        "d37"
      ],
      "type": "extrude",
      "sketch": 30,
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
      "id": 32,
      "name": "Alca furo",
      "suppressed": false,
      "param_names": [
        "d38"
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
            "pos": [12.0, 30.0],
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
      "id": 33,
      "name": "Alca furo",
      "suppressed": false,
      "param_names": [
        "d39"
      ],
      "type": "extrude",
      "sketch": 32,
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
      "id": 34,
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
            "pos": [31.6, -26.9],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [27.4, -22.699999999999996],
            "fixed": false
          },
          {
            "id": "a1.center",
            "pos": [31.599999999999998, -22.7],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [60.39999999999999, -26.9],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [64.6, -22.699999999999996],
            "fixed": false
          },
          {
            "id": "a2.center",
            "pos": [60.39999999999999, -22.7],
            "fixed": false
          },
          {
            "id": "p9",
            "pos": [64.6, 22.699999999999996],
            "fixed": false
          },
          {
            "id": "p10",
            "pos": [60.39999999999999, 26.9],
            "fixed": false
          },
          {
            "id": "a3.center",
            "pos": [60.39999999999999, 22.7],
            "fixed": false
          },
          {
            "id": "p11",
            "pos": [31.6, 26.9],
            "fixed": false
          },
          {
            "id": "p12",
            "pos": [27.4, 22.699999999999996],
            "fixed": false
          },
          {
            "id": "a4.center",
            "pos": [31.599999999999998, 22.7],
            "fixed": false
          },
          {
            "id": "p13",
            "pos": [45.99999999999999, 0.0],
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
            "value": 4.2,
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
      "name": "Tampa",
      "suppressed": false,
      "body_names": [
        "Tampa"
      ],
      "param_names": [
        "d41"
      ],
      "type": "extrude",
      "sketch": 34,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "1.2",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "new_body"
    },
    {
      "id": 36,
      "name": "Fillet3",
      "suppressed": false,
      "param_names": [
        "d42"
      ],
      "edge_refs": [
        {
          "dir": [1.0, 0.0, 0.0],
          "min": [27.4, -26.9, 0.0],
          "max": [64.6, 26.900000000000002, 1.2]
        }
      ],
      "edge_names": [
        "F35:side:l1|F35:start"
      ],
      "type": "fillet",
      "edges": [
        [46.0, -26.9, 0.0]
      ],
      "radius": "1",
      "body": "Tampa",
      "turn": "auto"
    },
    {
      "id": 37,
      "name": "Abas encaixe",
      "suppressed": false,
      "param_names": [
        "d43"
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
            "pos": [35.0, 24.7],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [57.0, 24.7],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [57.0, 25.5],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [35.0, 25.5],
            "fixed": false
          },
          {
            "id": "p5",
            "pos": [35.0, -25.5],
            "fixed": false
          },
          {
            "id": "p6",
            "pos": [57.0, -25.5],
            "fixed": false
          },
          {
            "id": "p7",
            "pos": [57.0, -24.7],
            "fixed": false
          },
          {
            "id": "p8",
            "pos": [35.0, -24.7],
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
      "id": 38,
      "name": "Abas encaixe",
      "suppressed": false,
      "param_names": [
        "d44"
      ],
      "type": "extrude",
      "sketch": 37,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "2.5",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Tampa"
      ]
    },
    {
      "id": 39,
      "name": "Friso cima",
      "suppressed": false,
      "param_names": [
        "d45"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "25.45"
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
            "pos": [37.0, -2.95],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [55.0, -2.95],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [55.0, -1.95],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [37.0, -1.95],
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
      "id": 40,
      "name": "Friso cima",
      "suppressed": false,
      "param_names": [
        "d46"
      ],
      "type": "extrude",
      "sketch": 39,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "0.55",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Tampa"
      ]
    },
    {
      "id": 41,
      "name": "Friso baixo",
      "suppressed": false,
      "param_names": [
        "d47"
      ],
      "type": "sketch",
      "plane": {
        "type": "offset",
        "base": {
          "type": "origin",
          "name": "XZ"
        },
        "distance": "-26"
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
            "pos": [37.0, -2.95],
            "fixed": false
          },
          {
            "id": "p2",
            "pos": [55.0, -2.95],
            "fixed": false
          },
          {
            "id": "p3",
            "pos": [55.0, -1.95],
            "fixed": false
          },
          {
            "id": "p4",
            "pos": [37.0, -1.95],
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
      "id": 42,
      "name": "Friso baixo",
      "suppressed": false,
      "param_names": [
        "d48"
      ],
      "type": "extrude",
      "sketch": 41,
      "profiles": {
        "type": "all"
      },
      "extent": {
        "distance": "0.55",
        "convention": "total_distance",
        "direction": "positive"
      },
      "operation": "join",
      "targets": [
        "Tampa"
      ]
    }
  ],
  "next_id": 43,
  "next_component_color_index": 0
}