package com.example.pos.repository;

import com.example.pos.model.Purchase;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.util.List;

public interface PurchaseRepository extends JpaRepository<Purchase, Long> {

    @Query(value = "SELECT product_id, COUNT(*) as cnt FROM purchases WHERE user_id = :userId GROUP BY product_id ORDER BY cnt DESC LIMIT :limit", nativeQuery = true)
    List<Object[]> findTopProductsByUser(@Param("userId") String userId, @Param("limit") int limit);
}
