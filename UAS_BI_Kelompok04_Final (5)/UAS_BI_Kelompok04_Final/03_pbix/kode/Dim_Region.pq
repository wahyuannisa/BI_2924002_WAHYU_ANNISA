let
    Blok = Text.Combine({
        "H4sIAAAAAAACA4uOVnJOzSspSsxRitWJVnJNLC4BM4LzS0sywKzwVJBQLAB9TD2oKQAAAA=="
    }),
    Sumber = Json.Document(Binary.Decompress(Binary.FromText(Blok, BinaryEncoding.Base64), Compression.GZip)),
    Baris = Table.FromRows(Sumber, {"Region"}),
    Tipe = Table.TransformColumnTypes(Baris, {{"Region", type text}}, "en-US")
in
    Tipe