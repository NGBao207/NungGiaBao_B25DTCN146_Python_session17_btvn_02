from functools import reduce


product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def show_labels():
    """
    Hiển thị tem nhãn sản phẩm.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {id:<10} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"

    for product in product_list:
        try:
            info = product.split("-")

            if len(info) != 4:
                raise IndexError

            data = {
                "id": info[0],
                "name": info[1],
                "price": f"{int(info[2]):,}",
                "rating": info[3]
            }

            print(template.format_map(data))

        except IndexError:
            print(f"Bỏ qua sản phẩm {info[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Bỏ qua sản phẩm {info[0]} do dữ liệu không hợp lệ")


def sort_products():
    """
    Sắp xếp theo:
    Rating giảm dần.
    Nếu bằng nhau thì Giá tăng dần.
    """
    valid_products = []

    for product in product_list:
        try:
            info = product.split("-")

            if len(info) != 4:
                raise IndexError

            if not info[2].isdigit():
                raise ValueError

            float(info[3])

            valid_products.append(product)

        except IndexError:
            print(f"Bỏ qua sản phẩm {info[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Bỏ qua sản phẩm {info[0]} do dữ liệu không hợp lệ")

    valid_products.sort(
        key=lambda x: (
            -float(x.split("-")[3]),
            int(x.split("-")[2])
        )
    )

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công!")

    for index, product in enumerate(valid_products, start=1):
        print(f"{index}. {product}")


def total_inventory():
    """
    Tính tổng giá trị kho bằng reduce().
    """
    prices = []

    for product in product_list:
        try:
            info = product.split("-")

            if len(info) != 4:
                raise IndexError

            if info[2].isdigit():
                prices.append(int(info[2]))
            else:
                raise ValueError

        except IndexError:
            print(f"Bỏ qua sản phẩm {info[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Bỏ qua sản phẩm {info[0]} do dữ liệu không hợp lệ")

    total = reduce(lambda x, y: x + y, prices, 0)

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")


def show_menu():
    """
    Hiển thị menu.
    """
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")


def main():

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                show_labels()

            case "2":
                sort_products()

            case "3":
                total_inventory()

            case "4":
                print("Đóng hệ thống. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()