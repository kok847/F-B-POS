package com.example.pos.config;

import com.example.pos.model.Product;
import com.example.pos.model.Purchase;
import com.example.pos.model.OrderItem;
import com.example.pos.repository.ProductRepository;
import com.example.pos.repository.PurchaseRepository;
import com.example.pos.repository.OrderRepository;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Component
public class DataInitializer implements ApplicationRunner {

    private final ProductRepository productRepository;
    private final PurchaseRepository purchaseRepository;

    public DataInitializer(ProductRepository productRepository, PurchaseRepository purchaseRepository) {
        this.productRepository = productRepository;
        this.purchaseRepository = purchaseRepository;
    }

    @Override
    @Transactional
    public void run(ApplicationArguments args) throws Exception {
        if (productRepository.count() > 0) return; // already seeded

        Product latte = productRepository.save(new Product("Latte", 350, 20));
        Product capp = productRepository.save(new Product("Cappuccino", 320, 15));
        Product esp = productRepository.save(new Product("Espresso", 220, 30));
        Product muffin = productRepository.save(new Product("Blueberry Muffin", 250, 25));

        // Sample purchases for recommender
        purchaseRepository.saveAll(List.of(
                new Purchase("alice", latte.getId(), 2),
                new Purchase("alice", esp.getId(), 1),
                new Purchase("bob", muffin.getId(), 3)
        ));
    }
}
