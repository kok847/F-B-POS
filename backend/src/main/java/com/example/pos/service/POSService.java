package com.example.pos.service;

import com.example.pos.model.OrderEntity;
import com.example.pos.model.OrderItem;
import com.example.pos.model.Product;
import com.example.pos.model.Purchase;
import com.example.pos.repository.OrderRepository;
import com.example.pos.repository.ProductRepository;
import com.example.pos.repository.PurchaseRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;

@Service
public class POSService {

    private final ProductRepository productRepository;
    private final OrderRepository orderRepository;
    private final PurchaseRepository purchaseRepository;

    public POSService(ProductRepository productRepository, OrderRepository orderRepository, PurchaseRepository purchaseRepository) {
        this.productRepository = productRepository;
        this.orderRepository = orderRepository;
        this.purchaseRepository = purchaseRepository;
    }

    public Product createProduct(String name, Integer priceCents, Integer stock) {
        Product p = new Product(name, priceCents, stock);
        return productRepository.save(p);
    }

    public List<Product> listProducts() {
        return productRepository.findAll();
    }

    @Transactional
    public OrderEntity createOrder(List<OrderItem> items, String userId) {
        OrderEntity order = new OrderEntity();
        int total = 0;
        for (OrderItem it : items) {
            Product prod = productRepository.findById(it.getProductId()).orElseThrow(() -> new IllegalArgumentException("product not found"));
            if (prod.getStock() < it.getQuantity()) throw new IllegalArgumentException("insufficient stock");
            prod.setStock(prod.getStock() - it.getQuantity());
            productRepository.save(prod);
            it.setOrder(order);
            total += prod.getPriceCents() * it.getQuantity();
            order.getItems().add(it);
        }
        order.setTotalCents(total);
        OrderEntity saved = orderRepository.save(order);

        if (userId != null && !userId.isBlank()) {
            List<Purchase> purchases = new ArrayList<>();
            for (OrderItem it : items) {
                purchases.add(new Purchase(userId, it.getProductId(), it.getQuantity()));
            }
            purchaseRepository.saveAll(purchases);
        }

        return saved;
    }

    public List<Product> recommendForUser(String userId, int limit) {
        if (userId == null || userId.isBlank()) return List.of();
        List<Object[]> rows = purchaseRepository.findTopProductsByUser(userId, limit);
        List<Product> result = new ArrayList<>();
        for (Object[] r : rows) {
            Number pid = (Number) r[0];
            productRepository.findById(pid.longValue()).ifPresent(result::add);
        }
        return result;
    }
}
