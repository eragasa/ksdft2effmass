JSON serialization contracts
============================

.. currentmodule:: ksdft2effmass.serialization

KSD re-exports the Project Koios abstract contracts ``JsonSerializer``,
``JsonDeserializer``, and ``JsonCodec``, and the ``StrWireEnum`` base. Existing
imports from ``ksdft2effmass.serialization`` remain supported. The abstract
contracts preserve both the exact record type and the JSON wire type. Direct
codecs use ``serialize`` and ``deserialize``. ``TypedJsonMappingSerializer``
and ``TypedJsonMappingDeserializer`` are the generic byte actions used by final
``to_json`` and ``from_json`` representation boundaries: ``to_json`` delegates
``to_dict`` to the serializer, while ``from_json`` delegates bytes to the deserializer
and then calls ``from_dict``. ActionObjects whose ``execute`` methods return
operational ResultObjects are not raw codecs and do not inherit these contracts.

``TypedJsonValueCodec`` owns the KSD scientific JSON format, including the
``__ksd_type__`` tag, tagged field validation, and canonical bytes. It preserves
fixed-width NumPy scalars and arrays, SciPy CSR arrays, PhysKit units and quantities,
registered enums, tuples, mappings, and records exposing typed mappings.

A private numerical payload converter handles dtype, shape, numeric bounds, and CSR
structure without receiving KSD tags or PhysKit units. PhysKit continues to own
unit and quantity semantics. A future shared Numerics component could take over
numerical conversion after contract review; KSD would still own the retained wire
format.

The codec rejects booleans and nonnumeric NumPy dtypes, nonfinite values, unsupported
extended-precision dtypes, integer overflow, duplicate JSON keys, nonstandard JSON
numeric constants, unregistered enums, malformed sparse indices, and ambiguous plain
mappings using its reserved tag key. Serialization emits deterministic UTF-8 bytes
with sorted keys and a final newline. Only two-dimensional sparse inputs are
supported; they are converted to canonical CSR without modifying the input data or
index buffers. Decoded standalone NumPy and SciPy CSR arrays have writable
buffers. PhysKit quantities retain their own storage contracts.

.. autoclass:: BaseTypedRecord
   :members:

.. autoclass:: JsonSerializer
   :members:

.. autoclass:: JsonDeserializer
   :members:

.. autoclass:: JsonCodec
   :members:

.. autoclass:: TypedJsonValueCodec
   :members:

.. autoclass:: TypedJsonMappingSerializer
   :members:

.. autoclass:: TypedJsonMappingDeserializer
   :members:
